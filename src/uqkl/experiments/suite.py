"""Article experiment grids, checked reuse, durable per-run commits and resume."""
import argparse
from dataclasses import asdict
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import platform
import shutil
import time
import numpy as np
import pandas as pd
import torch
from src.uqkl.configuration import ExperimentConfig
from src.uqkl.data.datasets import load_data
from src.uqkl.geometry.distances import compute_distance_matrices
from src.uqkl.experiments.collection import execute_run, MODEL_NAMES, SCENARIOS
from src.uqkl.storage.artifacts import ExperimentTracker, json_safe
ROOT=Path(__file__).resolve().parents[3]

def resolve(path):
    p=Path(path);return p.resolve() if p.is_absolute() else (ROOT/p).resolve()
def digest(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def write_json(path,value):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    temporary=path.with_suffix('.tmp');temporary.write_text(json.dumps(json_safe(value),indent=2,allow_nan=False)+'\n');temporary.replace(path)
def fingerprint(config,model):
    return hashlib.sha256(json.dumps({'config':config,'model':model},sort_keys=True).encode()).hexdigest()[:20]
def source_digest():
    h=hashlib.sha256()
    for p in sorted((ROOT/'src/uqkl').rglob('*.py'))+sorted((ROOT/'configs').rglob('*.json')):
        h.update(str(p.relative_to(ROOT)).encode());h.update(p.read_bytes())
    return h.hexdigest()

def historical_index(plan):
    entries=[];base=resolve(plan['historical_root'])
    for suite,name in [('ablation','ablation_runs_raw.csv'),('benchmark','runs_metrics_raw.csv')]:
        path=base/suite/'raw_data'/name
        if not path.exists():continue
        for r in pd.read_csv(path).to_dict('records'):
            folder=base/suite/'runs'/r['dataset']/Path(r['run_path']).name
            cp=folder/'config.json'
            if not cp.exists():raise FileNotFoundError(cp)
            entries.append(dict(model=r['model'],config=json.loads(cp.read_text()),folder=folder,metrics=r,kind='historical'))
    pilot=resolve(plan['pilot_root'])
    for cp in sorted(pilot.glob('runs/*/wd0_config.json')):
        mp=cp.with_name('wd0_metrics.json')
        if mp.exists():
            metrics=json.loads(mp.read_text());entries.append(dict(model=metrics['model'],config=json.loads(cp.read_text()),folder=cp.parent,metrics=metrics,kind='pilot'))
    return entries

def model_equivalent(model):
    return {'uqkl_euc':{'uqkl_euc','quantum_euclidean'},'uqkl_geo':{'uqkl_geo','uqvl_ka_geodesic'},'quantum_euclidean':{'uqkl_euc','quantum_euclidean'},'uqvl_ka_geodesic':{'uqkl_geo','uqvl_ka_geodesic'}}.get(model,{model})

def make_tasks(plan):
    tasks=[]
    for dataset in plan['datasets']:
        for seed in plan['seeds']:
            for model in plan['models']:
                for value in plan.get('values',[None]):
                    overrides={k:plan[k] for k in ('weight_decay','gamma','layers','b_neighbors')}
                    if plan.get('vary'):overrides[plan['vary']]=value
                    overrides.update(plan.get('overrides',{}));overrides['seed']=seed
                    if model in SCENARIOS:
                        _,mode,metric=SCENARIOS[model];overrides.update(cost_mode=mode,distance_metric=metric)
                    elif model=='quantum_euclidean':overrides.update(cost_mode='full',distance_metric='euclidean')
                    elif model=='uqvl_ka_geodesic':overrides.update(cost_mode='full',distance_metric='geodesic')
                    elif model=='ukml_classical':overrides['distance_metric']='euclidean'
                    else:overrides['distance_metric']='geodesic'
                    config=asdict(ExperimentConfig.for_dataset(dataset,**overrides));tasks.append(dict(config=config,model=model,id=fingerprint(config,model),gradient_every=plan.get('gradient_every',0)))
    if len({t['id'] for t in tasks})!=len(tasks):raise ValueError('Duplicate grid tasks')
    return tasks

def find_match(task,index):
    names=model_equivalent(task['model'])
    return next((e for e in index if e['model'] in names and e['config']==task['config']),None)

def artifact(folder,name):
    p=Path(folder)/name
    if not p.is_file():raise FileNotFoundError(p)
    return p

def prepare_inputs(task,index):
    """Load saved preprocessed X. Recompute matrices only when the condition changes."""
    c=task['config']; keys=('dataset_name','seed','n_samples','noise','use_pca','standardize_features','n_qubits','pinwheel_arms','pinwheel_rad','pinwheel_rate')
    original=next((e for e in index if all(c[k]==e['config'].get(k) for k in keys)),None)
    if original:
        name='wd0_arrays.npz' if original['kind']=='pilot' else 'arrays.npz'
        a=np.load(artifact(original['folder'],name));X=a['X'].copy();y=a['y_true'].copy();raw=a['X_raw'].copy() if 'X_raw' in a else X.copy()
        if original['kind']=='historical':
            # Check saved initializer when its shape matches the new architecture.
            torch.manual_seed(c['seed']);w=.5*torch.randn(c['layers'],c['n_qubits'],3)
            if 'initial_weights' in a and a['initial_weights'].shape==tuple(w.shape) and not np.array_equal(a['initial_weights'],w.numpy()):raise ValueError('Saved initialization differs from current RNG')
        return X,y,raw,original
    config=ExperimentConfig(**c);X,y,raw=load_data(config);return X,y,raw,None

def completed(folder,task,verify=True):
    commit=folder/'commit.json'
    if not commit.exists():return False
    record=json.loads(commit.read_text())
    if record['task']!=task:raise ValueError('Resume task/config mismatch')
    for name,sha in record['files'].items():
        if verify and digest(folder/name)!=sha:raise ValueError(f'Artifact checksum mismatch: {folder/name}')
    return True

def commit_run(folder,task,origin):
    files={p.name:digest(p) for p in folder.iterdir() if p.is_file() and p.name!='commit.json'}
    write_json(folder/'commit.json',dict(task=task,origin=origin,files=files))

def import_run(task,entry,folder):
    folder.mkdir(parents=True,exist_ok=False);source=entry['folder']
    names={'arrays.npz':'wd0_arrays.npz','history.csv':'wd0_history.csv','config.json':'wd0_config.json','metrics.json':'wd0_metrics.json'} if entry['kind']=='pilot' else {n:n for n in ['arrays.npz','history.csv','config.json','metrics.json','checkpoint.json','diagnostics.csv']}
    for target,original in names.items():
        p=source/original
        if p.exists():shutil.copy2(p,folder/target)
    artifact(folder,'arrays.npz');a=np.load(folder/'arrays.npz')
    if 'kernel' in a and not np.isfinite(a['kernel']).all():raise ValueError('Nonfinite saved kernel')
    metrics={**entry['metrics'],'model':task['model'],'dataset':task['config']['dataset_name'],'seed':task['config']['seed'],'reused':True,'source_kind':entry['kind'],'source_path':str(source)}
    metrics.update(n_samples_effective=len(a['X']),n_features=a['X'].shape[1],n_qubits=task['config']['n_qubits'],max_epochs=task['config']['epochs'])
    if 'time' not in metrics: metrics['time']=metrics.get('total_seconds')
    write_json(folder/'config.json',task['config']);write_json(folder/'metrics.json',metrics)
    commit_run(folder,task,dict(kind=entry['kind'],path=str(source),source_files={p.name:digest(p) for p in source.iterdir() if p.is_file()}))

class DirectTracker(ExperimentTracker):
    def __init__(self,folder):self.run_dir=folder;self.base_dir=folder.parent
    def create_run_folder(self,config,model_name='uqkl'):self.run_dir.mkdir(parents=True,exist_ok=False);return self.run_dir
    def save_metrics_and_summary(self,config_dict,metrics,exec_time):write_json(self.run_dir/'metrics.json',{**metrics,'execution_time_sec':exec_time})

def execute(task,index,folder):
    X,y,raw,source=prepare_inputs(task,index);c=ExperimentConfig(**task['config']);tracker=DirectTracker(folder)
    c.gradient_every=task.get('gradient_every',0) or 1
    metrics=execute_run(c,X,y,raw,task['model'],tracker,c.seed-42,scenario=task['model'] in SCENARIOS,collect_diagnostics=task.get('gradient_every',0)>0)
    metrics.update(reused=False,source_kind='state_backend',input_source=str(source['folder']) if source else 'generated',backend='state',dtype='float32',weight_decay=c.weight_decay,inputs_sha256=hashlib.sha256(np.ascontiguousarray(X).tobytes()).hexdigest())
    if task['model'] in SCENARIOS:
        from scipy.sparse.csgraph import connected_components
        from sklearn.neighbors import kneighbors_graph
        graph=kneighbors_graph(X,n_neighbors=c.b_neighbors,mode='distance')
        n_components=connected_components(graph,directed=False,return_labels=False)
        a=np.load(folder/'arrays.npz');K=a['kernel'];y=a['y_true'];off=~np.eye(len(X),dtype=bool);same=y[:,None]==y[None,:]
        metrics.update(graph_components=int(n_components),graph_disconnected=bool(n_components>1),affinity_same_class=float(K[off&same].mean()),affinity_between_classes=float(K[off&~same].mean()),kernel_eigenvalue_min=float(np.linalg.eigvalsh(K).min()))
    write_json(folder/'metrics.json',metrics);commit_run(folder,task,dict(kind='executed',input_source=metrics['input_source']))

def refresh_summary(output,tasks):
    rows=[]
    for t in tasks:
        folder=output/'runs'/t['id']
        if completed(folder,t,verify=False):
            row=json.loads((folder/'metrics.json').read_text());row.update(task_id=t['id'],run_path=str(folder.relative_to(output)),**{k:t['config'][k] for k in ('weight_decay','gamma','layers','b_neighbors','cost_mode','distance_metric')});rows.append(row)
    tmp=output/'runs_metrics.tmp';pd.DataFrame(rows).to_csv(tmp,index=False);tmp.replace(output/'runs_metrics.csv');return rows

def run(plan,dry_run=False,limit=None):
    torch.set_num_threads(1);tasks=make_tasks(plan);index=historical_index(plan);output=resolve(plan['output_root'])/plan['block']
    counts={'block':plan['block'],'total':len(tasks),'reuse':sum(find_match(t,index) is not None for t in tasks) if plan['reuse'] else 0}
    counts['new']=counts['total']-counts['reuse'];pending=[t for t in tasks if not plan['reuse'] or find_match(t,index) is None];counts['new_training_runs']=sum(t['model'] not in ('uqkl_untrained','kernel_kmeans','spectral_knn','spectral_rbf','spectral_geo') for t in pending);counts['new_evaluations_without_training']=counts['new']-counts['new_training_runs'];counts['output']=str(output);print(json.dumps(counts,indent=2),flush=True)
    if dry_run:return counts
    output.mkdir(parents=True,exist_ok=True);mp=output/'manifest.json';sha=source_digest()
    manifest=json.loads(mp.read_text()) if mp.exists() else dict(schema_version=2,plan=plan,source_sha256=sha,created_at=datetime.now(timezone.utc).isoformat(),python=platform.python_version(),packages={p:version(p) for p in ['torch','pennylane','numpy','scipy','scikit-learn']},platform=platform.platform(),completed_runs=0)
    if manifest['plan']!=plan or manifest['source_sha256']!=sha:raise ValueError('Resume requires identical plan and source code; use a new output root')
    manifest.update(status='running',expected_runs=len(tasks));write_json(mp,manifest);processed=0;start=time.perf_counter()
    try:
        for task in tasks:
            folder=output/'runs'/task['id']
            if completed(folder,task):continue
            if limit is not None and processed>=limit:break
            if folder.exists():
                # Preserve incomplete work for diagnosis, then retry from original inputs.
                failed=output/'incomplete'/f"{task['id']}_{time.time_ns()}";failed.parent.mkdir(exist_ok=True);folder.rename(failed)
            entry=find_match(task,index) if plan['reuse'] else None
            if entry:import_run(task,entry,folder)
            else:execute(task,index,folder)
            processed+=1;rows=refresh_summary(output,tasks);manifest.update(completed_runs=len(rows));write_json(mp,manifest)
            print(f"{plan['block']} {len(rows)}/{len(tasks)} {task['config']['dataset_name']} {task['model']} seed={task['config']['seed']} {'reused' if entry else 'evaluated' if task['model']=='uqkl_untrained' else 'executed'}",flush=True)
        rows=refresh_summary(output,tasks);manifest.update(status='complete' if len(rows)==len(tasks) else 'incomplete',completed_runs=len(rows),last_elapsed_seconds=time.perf_counter()-start);write_json(mp,manifest)
    except Exception as error:
        manifest.update(status='failed',error=str(error));write_json(mp,manifest);raise
    return manifest

def cli(block,argv=None):
    parser=argparse.ArgumentParser(description=f'Run {block} grid with checked reuse and resume')
    parser.add_argument('--config',type=Path,default=ROOT/f'configs/experiments/{block}.json');parser.add_argument('--dry-run',action='store_true');parser.add_argument('--limit',type=int);parser.add_argument('--output-root');parser.add_argument('--no-reuse',action='store_true');parser.add_argument('--datasets',nargs='+');parser.add_argument('--seeds',nargs='+',type=int);parser.add_argument('--epochs',type=int);parser.add_argument('--layers',type=int);parser.add_argument('--n-samples',type=int)
    args=parser.parse_args(argv);plan=json.loads(args.config.read_text())
    if plan['block']!=block:raise ValueError('Configuration block mismatch')
    if args.limit is not None and args.limit<1:parser.error('limit must be positive')
    for name in ['output_root','datasets','seeds']:
        if getattr(args,name) is not None:plan[name]=getattr(args,name)
    if args.no_reuse:plan['reuse']=False
    for name in ['epochs','layers','n_samples']:
        if getattr(args,name) is not None:plan.setdefault('overrides',{})[name]=getattr(args,name)
    if not plan['datasets'] or not plan['models'] or not plan['seeds']:raise ValueError('Empty grid')
    if len(plan['seeds'])!=len(set(plan['seeds'])) or len(plan['datasets'])!=len(set(plan['datasets'])):raise ValueError('Duplicate datasets/seeds')
    return run(plan,args.dry_run,args.limit)
