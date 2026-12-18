"""Validate saved collection contracts, independent of historical paper numbers."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

from src.uqkl.experiments.collection import MODEL_NAMES, SCENARIOS


def validate_collection(directory, allow_incomplete=False):
    directory = Path(directory)
    manifest = json.loads((directory / 'manifest.json').read_text())
    allowed_status = ('complete', 'running', 'failed') if allow_incomplete else ('complete',)
    if manifest.get('schema_version') != 1 or manifest.get('status') not in allowed_status:
        raise ValueError('Collection must be complete with schema_version=1')
    args, suite = manifest['arguments'], manifest['suite']
    if suite not in ('benchmark', 'ablation'):
        raise ValueError('Unknown suite')
    filename = 'runs_metrics_raw.csv' if suite == 'benchmark' else 'ablation_runs_raw.csv'
    data = pd.read_csv(directory / 'raw_data' / filename)
    required = {'dataset', 'model', 'seed', 'gamma', 'run_path', 'ari', 'nmi', 'n_samples_effective', 'n_features'}
    if not required.issubset(data.columns):
        raise ValueError(f'Missing columns: {sorted(required - set(data.columns))}')
    requested = args['models'] if suite == 'benchmark' else args['scenarios']
    registry = MODEL_NAMES if suite == 'benchmark' else SCENARIOS
    models = list(registry) if 'all' in requested else requested
    expected = set()
    for dataset in args['datasets']:
        for seed in range(args['seed'], args['seed'] + args['n_runs']):
            for model in models:
                if suite == 'ablation':
                    gammas = [args['gamma']]
                else:
                    gammas = args['gammas'] if model in ('ukml_classical', 'quantum_euclidean', 'uqvl_ka_geodesic') else [None]
                expected.update((dataset, model, seed, gamma) for gamma in gammas)
    actual = {(row.dataset, row.model, row.seed, None if pd.isna(row.gamma) else row.gamma)
              for row in data.itertuples()}
    keys_valid = actual.issubset(expected) if allow_incomplete else actual == expected
    if not keys_valid or len(actual) != len(data) or len(data) != manifest['completed_runs']:
        raise ValueError('Missing, extra or duplicate run keys')
    if not np.isfinite(data[['ari', 'nmi']].to_numpy()).all():
        raise ValueError('External metrics must be finite')
    for row in data.itertuples():
        run = (directory / 'runs' / row.run_path).resolve()
        if not run.is_relative_to((directory / 'runs').resolve()):
            raise ValueError('Run path escapes collection directory')
        config = json.loads((run / 'config.json').read_text())
        metrics = json.loads((run / 'metrics.json').read_text())
        if config['seed'] != row.seed or config['dataset_name'] != row.dataset or metrics['model'] != row.model:
            raise ValueError('Run configuration does not match summary')
        for key in ('ari', 'nmi'):
            if not np.isclose(metrics[key], getattr(row, key), rtol=1e-12, atol=1e-12):
                raise ValueError(f'{key} does not match saved metrics')
        with np.load(run / 'arrays.npz', allow_pickle=False) as arrays:
            n = len(arrays['X'])
            if n != row.n_samples_effective or arrays['X'].shape[1] != row.n_features:
                raise ValueError('Saved data shape does not match summary')
            if len(arrays['y_true']) != n or len(arrays['labels']) != n:
                raise ValueError('Label/sample alignment mismatch')
            if 'kernel' in arrays:
                K = arrays['kernel']
                if K.shape != (n, n) or not np.isfinite(K).all() or not np.allclose(K, K.T):
                    raise ValueError('Invalid saved kernel')
            if 'weights' in arrays:
                if arrays['weights'].shape != (config['layers'], config['n_qubits'], 3):
                    raise ValueError('Quantum parameter shape mismatch')
                if config['cost_mode'] == 'untrained':
                    if row.stopped_epoch != 0 or not np.array_equal(arrays['weights'], arrays['initial_weights']):
                        raise ValueError('Untrained scenario performed optimization')
        if (run / 'history.csv').exists():
            history = pd.read_csv(run / 'history.csv')
            if len(history) and not np.isfinite(history[['loss', 'rec', 'dist_weighted']].to_numpy()).all():
                raise ValueError('Nonfinite history')
        if suite == 'ablation' and args.get('collect_diagnostics', False) and row.model in ('uqkl_euc', 'uqkl_geo'):
            diagnostics = pd.read_csv(run / 'diagnostics.csv')
            expected_epochs = np.arange(int(row.stopped_epoch) + 1)
            if not np.array_equal(diagnostics['epoch'].to_numpy(), expected_epochs):
                raise ValueError('Diagnostic epochs are incomplete')
            columns = ['rec', 'dist_unweighted', 'dist_weighted', 'gamma', 'grad_rec_norm',
                       'grad_dist_weighted_norm', 'grad_active_norm', 'weight_displacement']
            if not np.isfinite(diagnostics[columns].to_numpy()).all():
                raise ValueError('Nonfinite gradient diagnostics')
            norms = diagnostics[['grad_rec_norm', 'grad_dist_weighted_norm']]
            defined = (norms > 0).all(axis=1)
            if diagnostics.loc[defined, 'grad_cosine'].isna().any() or (diagnostics.loc[defined, 'grad_cosine'].abs() > 1.00001).any():
                raise ValueError('Invalid gradient alignment')
            if diagnostics.loc[~defined, 'grad_cosine'].notna().any():
                raise ValueError('Zero gradient must have undefined alignment')
            if not np.allclose(diagnostics['dist_weighted'], diagnostics['gamma'] * diagnostics['dist_unweighted']):
                raise ValueError('Inconsistent weighted distortion')
    return {'suite': suite, 'runs': len(data), 'datasets': len(args['datasets']), 'models': len(models), 'status': 'passed'}
