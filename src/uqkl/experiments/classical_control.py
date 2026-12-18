"""Matched-objective classical control, saved-input pairing and resumable pilot/full grids."""
import argparse
from dataclasses import asdict
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import time

import numpy as np
import pandas as pd
import torch
from sklearn.cluster import SpectralClustering

from src.uqkl.analysis.metrics import evaluate_metrics
from src.uqkl.baselines.mlp_kernel import MLPKernel
from src.uqkl.configuration import ExperimentConfig
from src.uqkl.experiments.suite import ROOT, commit_run, completed, digest, fingerprint, source_digest, write_json
from src.uqkl.objectives.cost import uqkl_cost
from src.uqkl.storage.artifacts import ExperimentTracker
from src.uqkl.training.optimizer import train_model

MODELS = {'mlp_rbf_euc': 'quantum_euclidean', 'mlp_rbf_geo': 'uqvl_ka_geodesic', 'mlp_rbf_untrained': 'quantum_euclidean'}

def make_tasks(protocol):
    source = ROOT / protocol['reference_root']
    manifest = json.loads((source / 'manifest.json').read_text())
    if manifest['status'] != 'complete':
        raise ValueError('Reference quantum benchmark must be complete')
    frame = pd.read_csv(source / 'runs_metrics.csv')
    tasks = []
    for dataset in protocol['datasets']:
        for seed in protocol['seeds']:
            for model, reference in MODELS.items():
                match = frame[(frame.dataset == dataset) & (frame.seed == seed) & (frame.model == reference)]
                if len(match) != 1:
                    raise ValueError(f'Missing/duplicate reference: {dataset}, {seed}, {reference}')
                row = match.iloc[0]
                folder = source / row.run_path
                config = json.loads((folder / 'config.json').read_text())
                config['cost_mode'] = 'untrained' if model == 'mlp_rbf_untrained' else 'full'
                if any(config[key] != value for key, value in protocol['matched_settings'].items()):
                    raise ValueError('Reference config differs from matched protocol')
                d = int(row.n_features)
                budget = 3 * config['n_qubits'] * config['layers']
                kernel = MLPKernel(d, budget)
                architecture = {'kind': 'tanh_mlp_rbf_v1', 'input_dimension': d, 'output_dimension': d,
                                'hidden_dimension': kernel.h, 'parameters': kernel.n_parameters,
                                'reference_quantum_parameters': budget, 'rbf_width': 1.0,
                                'output_bias': False, 'initialization': 'linear_fan_in_uniform'}
                task = {'config': config, 'model': model, 'architecture': architecture,
                        'reference_run': str(folder.relative_to(ROOT)),
                        'reference_commit_sha256': digest(folder / 'commit.json')}
                task['id'] = fingerprint(task, model)
                tasks.append(task)
    if len({t['id'] for t in tasks}) != len(tasks):
        raise ValueError('Duplicate tasks')
    return tasks

def execute(task, folder):
    reference = ROOT / task['reference_run']
    commit = json.loads((reference / 'commit.json').read_text())
    if digest(reference / 'commit.json') != task['reference_commit_sha256']:
        raise ValueError('Reference commit changed')
    for name in ('arrays.npz', 'config.json', 'metrics.json'):
        if digest(reference / name) != commit['files'][name]:
            raise ValueError(f'Reference artifact changed: {name}')
    with np.load(reference / 'arrays.npz') as arrays:
        X, y, raw = arrays['X'].copy(), arrays['y_true'].copy(), arrays['X_raw'].copy()
        M, B = arrays['distances'].copy(), arrays['neighbors'].copy()
    config = ExperimentConfig(**task['config'])
    kernel = MLPKernel(X.shape[1], task['architecture']['reference_quantum_parameters'])
    initializer = kernel.initial_weights(config.seed)
    tensor = torch.tensor(X, dtype=torch.float32)
    Mt, Bt = torch.tensor(M, dtype=torch.float32), torch.tensor(B, dtype=torch.float32)
    started = time.perf_counter()
    weights, history, K = train_model(config, tensor, Mt, Bt, kernel, 'cpu',
                                     model_name=task['model'], initial_weights=initializer)
    training_seconds = time.perf_counter() - started
    labels = SpectralClustering(n_clusters=config.n_clusters, affinity='precomputed',
                               random_state=config.seed).fit_predict(K.numpy())
    elapsed = time.perf_counter() - started
    # Labels enter only here, after training and checkpoint selection.
    metrics = evaluate_metrics(X, labels, y_true=y)
    with torch.no_grad():
        full, rec, dist, _ = uqkl_cost(weights, tensor, Mt, Bt, config.gamma, kernel, cost_mode='full')
    metrics.update(dataset=config.dataset_name, model=task['model'], seed=config.seed,
                   time=elapsed, training_time_sec=training_seconds,
                   best_epoch=history['best_epoch'], stopped_epoch=len(history['loss']),
                   stop_reason=history['stop_reason'], best_loss=history.get('best_loss'),
                   evaluated_full_loss=float(full), rec=float(rec), dist_weighted=float(dist),
                   n_parameters=kernel.n_parameters,
                   reference_quantum_parameters=task['architecture']['reference_quantum_parameters'],
                   n_features=X.shape[1], n_samples_effective=len(X),
                   input_source=task['reference_run'], inputs_sha256=hashlib.sha256(np.ascontiguousarray(X).tobytes()).hexdigest(),
                   reused=False, **{k:getattr(config,k) for k in ('gamma','weight_decay','learning_rate','distance_metric','cost_mode','layers','b_neighbors')})
    folder.mkdir(parents=True, exist_ok=False)
    tracker = ExperimentTracker(folder.parent)
    tracker.run_dir = folder
    tracker.save_config(config)
    tracker.save_history(history)
    tracker.save_arrays(X=X, X_raw=raw, y_true=y, labels=labels, kernel=K.numpy(),
                        weights=weights.numpy(), initial_weights=history['initial_weights'].numpy(),
                        distances=M, neighbors=B, embedding=kernel.embedding(tensor,weights).detach().numpy())
    write_json(folder / 'architecture.json', task['architecture'])
    write_json(folder / 'metrics.json', metrics)
    commit_run(folder, task, {'kind':'classical_mlp_executed','reference_run':task['reference_run']})

def refresh(output, tasks):
    rows = []
    for task in tasks:
        folder = output / 'runs' / task['id']
        if completed(folder, task, verify=False):
            metrics = json.loads((folder / 'metrics.json').read_text())
            rows.append({**metrics,'task_id':task['id'],'run_path':str(folder.relative_to(output))})
    temp = output / 'runs_metrics.tmp'
    pd.DataFrame(rows).to_csv(temp, index=False)
    temp.replace(output / 'runs_metrics.csv')
    return rows

def analyze(output, tasks):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    frame = pd.read_csv(output / 'runs_metrics.csv')
    lookup = {task['id']:task for task in tasks}
    paired, references = [], {}
    for row in frame.itertuples():
        if row.model == 'mlp_rbf_untrained':
            continue
        task = lookup[row.task_id]
        reference = ROOT / task['reference_run']
        metrics = json.loads((reference / 'metrics.json').read_text())
        with np.load(reference / 'arrays.npz') as original, np.load(output / row.run_path / 'arrays.npz') as current:
            for name in ('X','X_raw','y_true','neighbors','distances'):
                if not np.array_equal(original[name],current[name]):
                    raise ValueError(f'Pairing failed for {name}')
        paired.append(dict(dataset=row.dataset,seed=row.seed,geometry=row.distance_metric,
                           classical_ari=row.ari,quantum_ari=metrics['ari'],
                           delta_classical_minus_quantum=row.ari-metrics['ari']))
        model = 'uqkl_euc' if row.model == 'mlp_rbf_euc' else 'uqkl_geo'
        references[(row.dataset,row.seed,model)] = dict(dataset=row.dataset,seed=row.seed,model=model,ari=metrics['ari'])
    folder = output / 'analysis';folder.mkdir(exist_ok=True)
    paired = pd.DataFrame(paired)
    paired.to_csv(folder / 'paired_comparison.csv',index=False)
    combined = pd.concat([frame[['dataset','seed','model','ari']],pd.DataFrame(references.values())],ignore_index=True)
    summary = combined.groupby(['dataset','model']).ari.agg(n='size',mean='mean',std='std').reset_index()
    summary.to_csv(folder / 'summary.csv',index=False)
    order = list(dict.fromkeys(frame.dataset)); fig, ax = plt.subplots(figsize=(9,4.8),layout='constrained')
    for model,offset,label in [('uqkl_euc',-.24,'UQKL Euc'),('mlp_rbf_euc',-.12,'MLP Euc'),('uqkl_geo',0,'UQKL Geo'),('mlp_rbf_geo',.12,'MLP Geo'),('mlp_rbf_untrained',.24,'MLP untrained')]:
        data = summary[summary.model == model].set_index('dataset').reindex(order)
        ax.errorbar(np.arange(len(order))+offset,data['mean'],yerr=data['std'].fillna(0),fmt='o',capsize=3,label=label,markersize=4)
    ax.set_xticks(range(len(order)),order,rotation=25,ha='right');ax.set_ylabel('ARI: mean and sample standard deviation')
    ax.set_ylim(-.15,1.12);ax.legend(fontsize=8,ncol=3);ax.grid(axis='y',alpha=.2)
    fig.savefig(folder / 'ari_comparison.png',dpi=180);plt.close(fig)
    complete = len(frame) == len(tasks)
    if complete:
        from src.uqkl.analysis.article import bootstrap_mean, holm, signed_rank
        tests=[]
        # Separate controlled-comparison family; do not rewrite the original seven-model tests.
        for geometry,group in paired.groupby('geometry'):
            delta=group.groupby('dataset').delta_classical_minus_quantum.mean().to_numpy()
            low,high=bootstrap_mean(delta)
            _, p_raw, _ = signed_rank(delta)
            tests.append(dict(geometry=geometry,n_datasets=len(delta),mean_delta=float(delta.mean()),ci95_low=low,ci95_high=high,p_raw=p_raw))
        values=holm([r['p_raw'] for r in tests])
        for row,value in zip(tests,values):row['p_holm']=value
        pd.DataFrame(tests).to_csv(folder / 'aggregate_contrasts.csv',index=False)
    report=['# Classical matched-objective control','',f'Completed evaluations: {len(frame)}/{len(tasks)}.',
            f'Trained runs: {int((frame.model != "mlp_rbf_untrained").sum())}; untrained controls: {int((frame.model == "mlp_rbf_untrained").sum())}.',
            '', 'Identical saved X, B and M verified for each trained quantum/classical pair. Reconstruction targets the original preprocessed X, not the learned MLP embedding.',
            '', ('The full grid is complete. The two planned aggregate contrasts use 16 dataset means and their own Holm correction family; see aggregate_contrasts.csv.' if complete else 'Results are descriptive while the full grid is incomplete. The pilot was specified as five datasets and five seeds; no parameters were selected using ARI.'),
            '', 'Training uses the shared active loss, coupled Adam, stopping and checkpoint rules. MLP initialization differs from the circuit; approximate parameter-count matching does not establish equal expressive capacity. Equal optimizer settings do not guarantee equally favorable optimization.',
            '', 'Recorded classical timing measures the current implementation and is not a controlled hardware-speed comparison with historical quantum timings.',
            '', '## ARI means','']
    pivot=summary.pivot(index='dataset',columns='model',values='mean')
    report += ['| Dataset | '+' | '.join(pivot.columns)+' |','|---|'+'---:|'*len(pivot.columns)]
    for dataset,row in pivot.iterrows():report.append('| '+dataset+' | '+' | '.join(f'{v:.3f}' for v in row)+' |')
    (folder / 'report.md').write_text('\n'.join(report)+'\n')
    return summary

def cli(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',type=Path,default=ROOT/'configs/experiments/classical_control.json')
    parser.add_argument('--stage',choices=['pilot','full'],default='pilot')
    parser.add_argument('--dry-run',action='store_true');parser.add_argument('--limit',type=int)
    parser.add_argument('--output-root',type=Path);parser.add_argument('--analyze-only',action='store_true')
    args=parser.parse_args(argv)
    if args.limit is not None and args.limit<1:parser.error('limit must be positive')
    protocol=json.loads(args.config.read_text());tasks=make_tasks(protocol)
    output=args.output_root or ROOT/protocol['output'];output=output.resolve()
    selected=[t for t in tasks if args.stage=='full' or (t['config']['dataset_name'] in protocol['pilot_datasets'] and t['config']['seed'] in protocol['pilot_seeds'])]
    counts=dict(stage=args.stage,selected=len(selected),trained=sum(t['model']!='mlp_rbf_untrained' for t in selected),untrained=sum(t['model']=='mlp_rbf_untrained' for t in selected),full_evaluations=len(tasks),output=str(output))
    print(json.dumps(counts,indent=2),flush=True)
    if args.dry_run:return counts
    torch.set_num_threads(1)
    if args.analyze_only:return analyze(output,tasks)
    output.mkdir(parents=True,exist_ok=True);mp=output/'manifest.json';sha=source_digest()
    manifest=json.loads(mp.read_text()) if mp.exists() else dict(protocol=protocol,source_sha256=sha,created_at=datetime.now(timezone.utc).isoformat(),packages={name:version(name) for name in ['torch','numpy','scipy','scikit-learn']})
    if manifest['protocol']!=protocol:
        raise ValueError('Resume needs identical protocol and source code; use a new output root')
    if manifest['source_sha256']!=sha:
        # A completed collection can be reanalyzed with newer report code.
        # Never mix new training with collection-time code from another hash.
        if not all(completed(output/'runs'/t['id'],t) for t in tasks):
            raise ValueError('Resume needs identical protocol and source code; use a new output root')
        manifest['analysis_source_sha256'] = sha
    write_json(output/'tasks.json',tasks);manifest.update(status='running',expected_runs=len(tasks),selected_stage=args.stage);write_json(mp,manifest)
    processed=0
    try:
        for task in selected:
            folder=output/'runs'/task['id']
            if completed(folder,task):continue
            if args.limit is not None and processed>=args.limit:break
            if folder.exists():
                destination=output/'incomplete'/f"{task['id']}_{time.time_ns()}";destination.parent.mkdir(exist_ok=True);folder.rename(destination)
            execute(task,folder);processed+=1
            rows=refresh(output,tasks);manifest.update(completed_runs=len(rows));write_json(mp,manifest)
            print(f"classical_control {len(rows)}/{len(tasks)} {task['config']['dataset_name']} {task['model']} seed={task['config']['seed']}",flush=True)
        rows=refresh(output,tasks)
        manifest.update(status='complete' if len(rows)==len(tasks) else 'incomplete',completed_runs=len(rows),
                        selected_stage_complete=all(completed(output/'runs'/t['id'],t,verify=False) for t in selected))
        write_json(mp,manifest)
        if rows:analyze(output,tasks)
    except Exception as error:
        manifest.update(status='failed',error=str(error));write_json(mp,manifest);raise
    return manifest
