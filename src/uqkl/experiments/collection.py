"""Shared execution and artifact capture for benchmark and ablation runners."""
from dataclasses import replace
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
from pathlib import Path
import platform
import subprocess
import time

import numpy as np
from scipy.spatial.distance import pdist
from sklearn.cluster import SpectralClustering
from sklearn.metrics.pairwise import rbf_kernel
import torch

from src.uqkl.baselines.clustering import geodesic_affinity, kernel_kmeans
from src.uqkl.geometry.distances import compute_distance_matrices
from src.uqkl.analysis.metrics import evaluate_metrics
from src.uqkl.quantum.model import setup_quantum_model, train_model
from src.uqkl.storage.artifacts import ExperimentTracker, save_json
from src.uqkl.baselines.umkl import train_classical_umkl

MODEL_NAMES = {
    'kernel_kmeans': 'Kernel K-Means', 'spectral_knn': 'Spectral-KNN',
    'spectral_rbf': 'Spectral-RBF', 'spectral_geo': 'Spectral-Geo',
    'ukml_classical': 'UMKL', 'quantum_euclidean': 'UQKL-Euc',
    'uqvl_ka_geodesic': 'UQKL-Geo',
}
SCENARIOS = {
    'uqkl_untrained': ('Untrained', 'untrained', 'euclidean'),
    'uqkl_rec_only': ('Rec Only', 'rec_only', 'euclidean'),
    'uqkl_euc_dist_only': ('Dist Only-Euc', 'dist_only', 'euclidean'),
    'uqkl_geo_dist_only': ('Dist Only-Geo', 'dist_only', 'geodesic'),
    'uqkl_euc': ('Full-Euc', 'full', 'euclidean'),
    'uqkl_geo': ('Full-Geo', 'full', 'geodesic'),
}


def median_rbf_gamma(X):
    distances = pdist(X)
    positive = distances[distances > 0]
    sigma = float(np.median(positive)) if positive.size else 1.
    return 1. / (2. * sigma**2)


def prepare_collection(output_dir, suite, arguments):
    """A fresh directory is mandatory; analysis must never mix protocols."""
    output = Path(output_dir)
    if output.exists() and any(output.iterdir()):
        raise FileExistsError(f'Output directory is not empty: {output}. Choose a new round directory.')
    output.mkdir(parents=True, exist_ok=True)
    root = Path(__file__).resolve().parents[3]
    files = sorted((root / 'src/uqkl').rglob('*.py')) + sorted((root / 'configs').rglob('*.json'))
    digest = hashlib.sha256()
    for file in files:
        digest.update(str(file.relative_to(root)).encode())
        digest.update(file.read_bytes())
    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=root, capture_output=True, text=True)
    status = subprocess.run(['git', 'status', '--porcelain'], cwd=root, capture_output=True, text=True)
    manifest = {
        'schema_version': 1, 'suite': suite, 'arguments': arguments,
        'source_sha256': digest.hexdigest(), 'commit': commit.stdout.strip() or None,
        'working_tree_status': status.stdout.splitlines(),
        'python': platform.python_version(), 'platform': platform.platform(),
        'packages': {name: version(name) for name in ['numpy', 'scipy', 'scikit-learn', 'torch', 'pennylane']},
        'status': 'running', 'completed_runs': 0,
        'started_at': datetime.now(timezone.utc).isoformat(),
    }
    save_json(output / 'manifest.json', manifest)
    return output, manifest


def quantum_result(config, X, distance_metric, cost_mode='full', verbose=False, collect_diagnostics=False):
    config = replace(config, distance_metric=distance_metric, cost_mode=cost_mode)
    M, D, Mt, Dt = compute_distance_matrices(X, config, 'cpu')
    tensor = torch.tensor(X, dtype=torch.float32)
    weights, history, kernel = train_model(config, tensor, Mt, Dt, setup_quantum_model(config), 'cpu', verbose=verbose, collect_diagnostics=collect_diagnostics)
    K = kernel.cpu().numpy()
    labels = SpectralClustering(n_clusters=config.n_clusters, affinity='precomputed', random_state=config.seed).fit_predict(K)
    arrays = {'kernel': K, 'weights': weights.cpu().numpy(),
              'initial_weights': history['initial_weights'].cpu().numpy(),
              'distances': M, 'neighbors': D}
    return config, labels, arrays, history


def execute_run(config, X, y, X_raw, model, tracker: ExperimentTracker, run_index, scenario=False, verbose=False, collect_diagnostics=False):
    start = time.perf_counter()
    arrays, history = {}, None
    kernel_gamma = None
    if scenario:
        display, mode, metric = SCENARIOS[model]
        config, labels, arrays, history = quantum_result(config, X, metric, mode, verbose, collect_diagnostics=collect_diagnostics and mode == "full")
    elif model in ('quantum_euclidean', 'uqvl_ka_geodesic'):
        display = MODEL_NAMES[model]
        metric = 'euclidean' if model == 'quantum_euclidean' else 'geodesic'
        config, labels, arrays, history = quantum_result(config, X, metric, verbose=verbose)
    elif model == 'ukml_classical':
        display = MODEL_NAMES[model]
        config = replace(config, distance_metric='euclidean')
        labels, K, mu, history = train_classical_umkl(
            X, n_clusters=config.n_clusters, b_neighbors=config.b_neighbors,
            gamma_dist=config.gamma, epochs=config.epochs, seed=config.seed)
        arrays = {'kernel': K, 'kernel_weights': mu, 'neighbors': history['bases']}
    elif model == 'spectral_knn':
        display = MODEL_NAMES[model]
        labels = SpectralClustering(n_clusters=config.n_clusters, affinity='nearest_neighbors',
                                   n_neighbors=config.b_neighbors, random_state=config.seed).fit_predict(X)
    else:
        display = MODEL_NAMES[model]
        if model == 'spectral_geo':
            config = replace(config, distance_metric='geodesic')
            M, D, _, _ = compute_distance_matrices(X, config, 'cpu')
            K, sigma = geodesic_affinity(M)
            kernel_gamma = 1. / (2 * sigma**2)
            arrays.update(distances=M, neighbors=D)
        else:
            kernel_gamma = median_rbf_gamma(X)
            K = rbf_kernel(X, gamma=kernel_gamma)
        arrays['kernel'] = K
        labels = (kernel_kmeans(K, config.n_clusters, seed=config.seed) if model == 'kernel_kmeans'
                  else SpectralClustering(n_clusters=config.n_clusters, affinity='precomputed', random_state=config.seed).fit_predict(K))
    duration = time.perf_counter() - start
    learned = scenario or model in ('ukml_classical', 'quantum_euclidean', 'uqvl_ka_geodesic')
    metrics = evaluate_metrics(X, labels, y_true=y)
    steps = 0 if history is None else (history['epochs'][-1] if 'epochs' in history else len(history['loss']))
    metrics.update(dataset=config.dataset_name, model=model, display_name=display,
                   run=run_index, seed=config.seed, gamma=config.gamma if learned else None,
                   final_gamma=config.gamma if learned else None, rbf_gamma=kernel_gamma,
                   cost_mode=config.cost_mode if learned else None,
                   distance_metric=config.distance_metric if learned or model == 'spectral_geo' else 'euclidean',
                   time=duration, stopped_epoch=steps,
                   max_epochs=0 if not learned or config.cost_mode == 'untrained' else config.epochs,
                   n_samples_effective=len(X), n_features=X.shape[1], n_qubits=config.n_qubits)
    if history is not None:
        metrics.update({key: history[key] for key in ('best_epoch', 'best_loss', 'stop_reason') if key in history})
    if scenario:
        diagnostic_time = 0.0 if history is None else history.get('diagnostic_time_sec', 0.0)
        metrics.update(diagnostics_collected=bool(history and 'diagnostics' in history),
                       diagnostic_time_sec=diagnostic_time,
                       time_excluding_diagnostics_sec=max(0., duration - diagnostic_time))
    path = tracker.create_run_folder(config, model)
    tracker.save_config(config)
    if history is not None:
        tracker.save_history(history)
    arrays.update(X=X, X_raw=X_raw, y_true=y, labels=labels)
    tracker.save_arrays(**arrays)
    tracker.save_metrics_and_summary({'dataset': config.dataset_name, 'model': model, 'seed': config.seed}, metrics, duration)
    metrics['run_path'] = str(path.relative_to(tracker.base_dir))
    return metrics


def finish_collection(output, manifest, rows, filename, error=None):
    import pandas as pd
    folder = output / 'raw_data'
    folder.mkdir(exist_ok=True)
    pd.DataFrame(rows).to_csv(folder / filename, index=False)
    manifest.update(status='failed' if error is not None else 'complete', completed_runs=len(rows),
                    finished_at=datetime.now(timezone.utc).isoformat())
    if error:
        manifest['error'] = str(error)
    save_json(output / 'manifest.json', manifest)
