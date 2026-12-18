"""Offline article analysis. No dataset loading, training or historical CSV fallback."""
import hashlib
from itertools import combinations
import json
from pathlib import Path
from datetime import datetime, timezone

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score

from src.uqkl.experiments.collection import MODEL_NAMES, SCENARIOS
from src.uqkl.storage.artifacts import save_json
from src.uqkl.storage.validation import validate_collection

SYNTHETIC = {'moons', 'circles', 'three_circles', 'pinwheel_2d', 'blobs', 'varied'}
MODELS = list(MODEL_NAMES)
ABLATION = list(SCENARIOS)
NAMES = {**MODEL_NAMES, **{key: value[0] for key, value in SCENARIOS.items()}}
FULL = ['uqkl_euc', 'uqkl_geo']
METRICS = ['ari', 'nmi', 'silhouette', 'davies_bouldin', 'calinski_harabasz', 'time', 'stopped_epoch', 'best_epoch']


def bootstrap_mean(values):
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    if not len(values):
        return np.nan, np.nan
    rng = np.random.default_rng(2026)
    means = values[rng.integers(0, len(values), (10000, len(values)))].mean(axis=1)
    return tuple(np.percentile(means, [2.5, 97.5]))


def holm(pvalues):
    p = np.asarray(pvalues, float)
    if not np.isfinite(p).all() or ((p < 0) | (p > 1)).any():
        raise ValueError('Holm requires the complete finite family')
    order = np.argsort(p, kind='stable')
    result = np.empty(len(p))
    result[order] = np.minimum(1, np.maximum.accumulate(p[order] * np.arange(len(p), 0, -1)))
    return result


def signed_rank(differences):
    """Exact conditional sign randomization with average ranks, zeros discarded.

    Dynamic programming handles ties explicitly without enumerating 2^n signs.
    No asymptotic/exact selection based on observed normality.
    """
    d = np.asarray(differences, float)
    if not np.isfinite(d).all() or len(d) < 3:
        raise ValueError('At least three finite pairs required')
    d = d[d != 0]
    if not len(d):
        return 0., 1., 0
    ranks = stats.rankdata(np.abs(d), method='average')
    # Average ranks are integers or half-integers: double them for exact DP.
    integer_ranks = np.rint(2*ranks).astype(int)
    total = ranks.sum()
    observed = abs(ranks[d > 0].sum() - total / 2)
    counts = np.array([1.])
    for rank in integer_ranks:
        updated = np.zeros(len(counts) + rank)
        updated[:len(counts)] += counts / 2
        updated[rank:] += counts / 2
        counts = updated
    sums = np.arange(len(counts)) / 2
    p = counts[np.abs(sums - total / 2) >= observed - 1e-12].sum()
    w = min(ranks[d > 0].sum(), ranks[d < 0].sum())
    return float(w), float(p), len(d)


def contrast(scores_a, scores_b, **identifiers):
    if not scores_a.index.equals(scores_b.index):
        raise ValueError('Pairs must have identical ordered keys')
    delta = scores_a.to_numpy(float) - scores_b.to_numpy(float)
    w, p, nonzero = signed_rank(delta)
    low, high = bootstrap_mean(delta)
    return {**identifiers, 'n_pairs': len(delta), 'n_nonzero': nonzero,
            'delta_ari': delta.mean(), 'ci95_low': low, 'ci95_high': high,
            'wilcoxon_w': w, 'p_raw': p,
            'test_method': 'exact sign distribution (rank-sum DP); average ranks; zero_method=wilcox; two-sided'}


def summarize(data):
    rows = []
    metrics = [metric for metric in METRICS + ['diagnostic_time_sec', 'time_excluding_diagnostics_sec'] if metric in data]
    for (dataset, model), group in data.groupby(['dataset', 'model'], sort=True):
        for metric in metrics:
            values = group[metric].dropna().to_numpy(float)
            low, high = bootstrap_mean(values)
            rows.append(dict(dataset=dataset, model=model, metric=metric, n=len(values),
                             missing=len(group)-len(values), mean=values.mean() if len(values) else np.nan,
                             std=values.std(ddof=1) if len(values)>1 else np.nan,
                             median=np.median(values) if len(values) else np.nan,
                             q25=np.percentile(values,25) if len(values) else np.nan,
                             q75=np.percentile(values,75) if len(values) else np.nan,
                             ci95_low=low, ci95_high=high))
    return pd.DataFrame(rows)


def top_runs(data):
    return data.sort_values(['dataset', 'model', 'ari', 'seed'], ascending=[True,True,False,True], kind='stable').drop_duplicates(['dataset','model']).copy()


def digest_array(array):
    a = np.ascontiguousarray(array)
    return hashlib.sha256(str((a.shape, str(a.dtype))).encode() + a.tobytes()).hexdigest()


def load_and_audit(directory, suite):
    directory = Path(directory)
    report = validate_collection(directory)
    if report['suite'] != suite:
        raise ValueError(f'Expected {suite}')
    manifest = json.loads((directory/'manifest.json').read_text())
    args = manifest['arguments']
    expected_runs = (30,) if suite == 'benchmark' else (10, 30)
    expected_datasets = (SYNTHETIC | {'iris','wine','breast_cancer','digits','sonar','vehicle','glass','ecoli','ionosphere','parkinsons'}
                         if suite == 'benchmark' else {'moons','circles','wine','breast_cancer','digits'})
    if args['n_runs'] not in expected_runs or args['seed'] != 42 or set(args['datasets']) != expected_datasets:
        raise ValueError(f'{suite}: collection does not match approved datasets/seeds/runs')
    filename = 'runs_metrics_raw.csv' if suite == 'benchmark' else 'ablation_runs_raw.csv'
    data = pd.read_csv(directory/'raw_data'/filename)
    if set(data.model) != set(MODELS if suite == 'benchmark' else ABLATION):
        raise ValueError('Model/scenario set differs from approved protocol')
    if not data.gamma.dropna().eq(1).all():
        raise ValueError('Only fixed gamma=1 is admitted; no label-based selection')
    paired, paired_weights, audits, curves, diagnostics, kernel_rows = {}, {}, [], [], [], []
    for row in data.itertuples():
        run = directory/'runs'/row.run_path
        config = json.loads((run/'config.json').read_text())
        if any(config[key] != value for key,value in {'layers':10, 'epochs':200, 'gamma':1., 'b_neighbors':5,
                'learning_rate':.05,'weight_decay':.01,'patience':25,'min_delta':1e-4,'min_delta_abs':1e-8,
                'use_early_stopping':True,'n_samples':200}.items()):
            raise ValueError(f'Unexpected run configuration: {run}')
        with np.load(run/'arrays.npz', allow_pickle=False) as arr:
            X,y,pred = arr['X'],arr['y_true'],arr['labels']
            ari, nmi = adjusted_rand_score(y,pred), normalized_mutual_info_score(y,pred)
            if not np.allclose([ari,nmi],[row.ari,row.nmi],atol=1e-12,rtol=1e-12):
                raise ValueError(f'Saved predictions disagree with metrics: {run}')
            pair = (row.dataset,row.seed)
            fingerprint = (digest_array(X),digest_array(y),digest_array(arr['X_raw']))
            if pair in paired and paired[pair] != fingerprint:
                raise ValueError(f'Unpaired data: {pair}')
            paired[pair] = fingerprint
            initial_hash = None
            if 'initial_weights' in arr:
                initial_hash = digest_array(arr['initial_weights'])
                if pair in paired_weights and paired_weights[pair] != initial_hash:
                    raise ValueError(f'Unpaired initialization: {pair}')
                paired_weights[pair] = initial_hash
            audits.append(dict(suite=suite,dataset=row.dataset,model=row.model,seed=row.seed,run_path=row.run_path,
                n=len(X),d_original=arr['X_raw'].shape[1],d_used=X.shape[1],qubits=config['n_qubits'],
                clusters=config['n_clusters'],classes_present=len(np.unique(y)),
                pca=bool(config['use_pca'] and arr['X_raw'].shape[1]>config['n_qubits']),
                x_sha256=fingerprint[0],y_sha256=fingerprint[1],raw_sha256=fingerprint[2],initial_sha256=initial_hash,
                ari_recomputed=ari,nmi_recomputed=nmi))
            if suite == 'ablation' and row.model in FULL:
                K=arr['kernel']; n=len(K); off=~np.eye(n,dtype=bool); same=y[:,None]==y[None,:]
                eigen=np.linalg.eigvalsh(K.astype(float)); positive=np.maximum(eigen,0); prob=positive/positive.sum()
                kernel_rows.append(dict(dataset=row.dataset,model=row.model,seed=row.seed,
                    mean_offdiag=K[off].mean(),mean_intraclass=K[off & same].mean(),
                    mean_interclass=K[off & ~same].mean(),min_eigenvalue=eigen.min(),
                    effective_rank=np.exp(-np.sum(prob[prob>0]*np.log(prob[prob>0]))),
                    local_affinity=K[arr['neighbors'].astype(bool)].mean()))
        if (run/'history.csv').exists():
            h=pd.read_csv(run/'history.csv')
            if len(h):
                h['dataset'],h['model'],h['seed']=row.dataset,row.model,row.seed
                h['is_checkpoint']=h.epoch.eq(row.best_epoch)
                checkpoint=h.loc[h.is_checkpoint,'loss']
                if len(checkpoint)!=1 or not np.isclose(checkpoint.iloc[0],row.best_loss,atol=1e-7):
                    raise ValueError(f'Checkpoint inconsistent: {run}')
                curves.append(h)
        if (run/'diagnostics.csv').exists():
            d=pd.read_csv(run/'diagnostics.csv'); d['dataset'],d['model'],d['seed']=row.dataset,row.model,row.seed
            d['is_checkpoint']=d.epoch.eq(row.best_epoch)
            diagnostics.append(d)
    return data,manifest,pd.DataFrame(audits), (pd.concat(curves,ignore_index=True) if curves else pd.DataFrame()), (pd.concat(diagnostics,ignore_index=True) if diagnostics else pd.DataFrame()),pd.DataFrame(kernel_rows)


def inference(benchmark, ablation):
    mean = benchmark.groupby(['dataset','model']).ari.mean().unstack().reindex(columns=MODELS).sort_index()
    contrasts, omnibus, ranks_rows, nemenyi = [], [], [], []
    comparisons = [(v,b) for v in MODELS[-2:] for b in MODELS[:5]] + [(MODELS[-1],MODELS[-2])]
    for scope, frame in [('all',mean),('real',mean.loc[~mean.index.isin(SYNTHETIC)]),('synthetic',mean.loc[mean.index.isin(SYNTHETIC)])]:
        n,k=frame.shape
        ranks=frame.rank(axis=1,ascending=False,method='average').mean()
        if (frame.nunique(axis=1)==1).all():
            chi,p=0.,1.
        else:
            chi,p=stats.friedmanchisquare(*[frame[m].to_numpy() for m in MODELS])
        denom=n*(k-1)-chi
        f=(n-1)*chi/denom if denom>1e-12 else np.inf
        p_f=stats.f.sf(f,k-1,(k-1)*(n-1))
        scale=np.sqrt(k*(k+1)/(6*n))
        cd=stats.studentized_range.ppf(.95,k,np.inf)/np.sqrt(2)*scale
        omnibus.append(dict(scope=scope,n_datasets=n,n_models=k,friedman_chi2=chi,p_friedman=p,
                             iman_davenport_f=f,p_iman_davenport=p_f,df1=k-1,df2=(k-1)*(n-1),cd=cd,alpha=.05))
        ranks_rows.extend(dict(scope=scope,model=m,mean_rank=ranks[m]) for m in MODELS)
        for a,b in combinations(MODELS,2):
            q=abs(ranks[a]-ranks[b])/scale*np.sqrt(2)
            nemenyi.append(dict(scope=scope,a=a,b=b,rank_difference=ranks[a]-ranks[b],
                                p_nemenyi=stats.studentized_range.sf(q,k,np.inf)))
        family=[contrast(frame[a],frame[b],scope=scope,a=a,b=b,unit='dataset') for a,b in comparisons]
        for item,p_adj in zip(family,holm([r['p_raw'] for r in family])):
            item.update(p_holm=p_adj,reject_holm=bool(p_adj<.05),family_size=11)
        contrasts.extend(family)
    abl=[]
    for dataset,group in ablation.groupby('dataset'):
        frame=group.pivot(index='seed',columns='model',values='ari').sort_index()
        for full,dist in [('uqkl_euc','uqkl_euc_dist_only'),('uqkl_geo','uqkl_geo_dist_only')]:
            for control in ['uqkl_untrained','uqkl_rec_only',dist]:
                abl.append(contrast(frame[full],frame[control],dataset=dataset,a=full,b=control,unit='paired_seed'))
    for item,p_adj in zip(abl,holm([r['p_raw'] for r in abl])):
        item.update(p_holm=p_adj,reject_holm=bool(p_adj<.05),family_size=30)
    return dict(omnibus=pd.DataFrame(omnibus),ranks=pd.DataFrame(ranks_rows),nemenyi=pd.DataFrame(nemenyi),
                benchmark_contrasts=pd.DataFrame(contrasts),ablation_contrasts=pd.DataFrame(abl))


def geometry_comparison(data):
    rows=[]
    for dataset,g in data.groupby('dataset'):
        for metric in ['ari','nmi','time']:
            frame=g.pivot(index='seed',columns='model',values=metric).sort_index()
            delta=frame[MODELS[-1]]-frame[MODELS[-2]]; low,high=bootstrap_mean(delta)
            rows.append(dict(dataset=dataset,metric=metric,n_pairs=len(delta),delta_geo_minus_euc=delta.mean(),
                             std_delta=delta.std(ddof=1),ci95_low=low,ci95_high=high))
    return pd.DataFrame(rows)


def optimization_summary(data):
    rows=[]
    for (dataset,model),g in data[data.best_epoch.notna()].groupby(['dataset','model']):
        rows.append(dict(dataset=dataset,model=model,n=len(g),mean_steps=g.stopped_epoch.mean(),
                         std_steps=g.stopped_epoch.std(ddof=1),mean_best_epoch=g.best_epoch.mean(),
                         initial_checkpoint_rate=g.best_epoch.eq(0).mean(),early_stopping_rate=g.stop_reason.eq('early_stopping').mean(),
                         max_epochs_rate=g.stop_reason.eq('max_epochs').mean(),mean_time=g.time.mean(),
                         mean_diagnostic_time=g.diagnostic_time_sec.mean() if 'diagnostic_time_sec' in g else 0.))
    return pd.DataFrame(rows)


def escape_tex(value):
    mapping={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
    return ''.join(mapping.get(c,c) for c in str(value))


def write_table(frame,path,caption,label):
    """CSV numeric companion plus escaped longtable; no styling-dependent maxima."""
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    frame.to_csv(path.with_suffix('.csv'),index=False)
    lines=[r'\begin{longtable}{'+'l'*len(frame.columns)+'}',
           r'\caption{'+escape_tex(caption)+r'}\label{'+label+r'}\\',r'\hline',
           ' & '.join(escape_tex(c) for c in frame.columns)+r' \\',r'\hline',r'\endfirsthead',
           ' & '.join(escape_tex(c) for c in frame.columns)+r' \\',r'\hline',r'\endhead']
    for row in frame.itertuples(index=False,name=None):
        cells=[]
        for v in row:
            if pd.isna(v): text='--'
            elif isinstance(v,(float,np.floating)): text=f'{v:.4g}'
            else: text=str(v)
            cells.append(escape_tex(text))
        lines.append(' & '.join(cells)+r' \\')
    lines.extend([r'\hline',r'\end{longtable}'])
    path.write_text('\n'.join(lines)+'\n')


def performance_table(summary,metric,models):
    rows=[]
    sub=summary[summary.metric.eq(metric)]
    for dataset,g in sub.groupby('dataset'):
        lookup=g.set_index('model')
        rows.append({'Dataset':dataset,**{NAMES[m]:f'{lookup.loc[m,"mean"]:.3f} ± {lookup.loc[m,"std"]:.3f}' for m in models}})
    return pd.DataFrame(rows)


def render_tables(analysis_dir,output_dir,selection='all',verify=True):
    a,o=Path(analysis_dir),Path(output_dir)
    if verify:
        manifest=json.loads((a/'analysis_manifest.json').read_text())
        if manifest.get('status')!='complete':
            raise ValueError('Rendering requires a completed central analysis')
        for name,digest in manifest['outputs_sha256'].items():
            if '/' not in name and name.endswith('.csv'):
                if hashlib.sha256((a/name).read_bytes()).hexdigest()!=digest:
                    raise ValueError(f'Analysis CSV was modified: {name}')
    o.mkdir(parents=True,exist_ok=True)
    def read(name): return pd.read_csv(a/(name+'.csv'))
    def put(frame,name,caption): write_table(frame,o/(name+'.tex'),caption,'tab:'+name)
    if selection in ('all','benchmark'):
        for metric in ('ari','nmi'):
            put(performance_table(read('benchmark_summary'),metric,MODELS),'table_benchmark_'+metric,f'Benchmark {metric.upper()}: mean ± sample standard deviation, 30 runs. Known cluster count.')
    if selection in ('all','ablation'):
        for metric in ('ari','nmi'):
            put(performance_table(read('ablation_summary'),metric,ABLATION),'table_ablation_'+metric,f'Ablation {metric.upper()}: mean ± sample standard deviation, paired runs (count in analysis summary).')
    if selection in ('all','tops'):
        t=read('top_runs')[['dataset','model','seed','ari','nmi','time']];t['model']=t.model.map(NAMES)
        put(t,'table_top_runs','Best observed ARI among 30 seeds; ties use lowest seed. NMI and time from the same run; descriptive selection.')
    if selection in ('all','hypothesis'):
        for name in ['benchmark_contrasts','ablation_contrasts']:
            frame=read(name)
            if name=='benchmark_contrasts': frame=frame[frame.scope.eq('all')]
            cols=(['dataset'] if 'dataset' in frame else [])+['a','b','n_pairs','delta_ari','ci95_low','ci95_high','p_raw','p_holm']
            frame=frame[cols].copy();frame['a']=frame.a.map(NAMES);frame['b']=frame.b.map(NAMES)
            put(frame,'table_'+name,'Paired ARI differences (a minus b), marginal 95% bootstrap intervals and two-sided Wilcoxon with Holm correction.')
        put(read('omnibus'),'table_omnibus','Friedman and Iman-Davenport; all datasets primary, real/synthetic secondary. CD from Nemenyi.')
    if selection in ('all','optimization'):
        for suite in ['benchmark','ablation']:
            frame=read(suite+'_optimization');frame['model']=frame.model.map(NAMES)
            put(frame,'table_'+suite+'_optimization','Evaluated steps, best checkpoint and stopping rates. Time in seconds; ablation time includes diagnostics.')
    if selection=='all':
        put(read('dataset_specs'),'table_datasets','Effective saved dataset specifications; min/max across seeds. PCA status from saved configuration and dimensions.')
        put(read('geometry_comparison'),'table_geometry','Paired Geo minus Euc differences by dataset; descriptive marginal 95% intervals. Time in seconds.')
        put(read('gradient_checkpoints'),'table_gradient_checkpoints','Full variants: diagnostics at each selected checkpoint. Gradients exclude Adam weight decay/adaptive update.')
        put(read('kernel_summary'),'table_kernel_summary','Full variants: saved kernel diagnostics averaged across collected seeds; diagonal excluded from affinity means.')


def run_analysis(benchmark_dir,ablation_dir,output_dir):
    output=Path(output_dir).resolve()
    sources=[Path(benchmark_dir).resolve(),Path(ablation_dir).resolve()]
    if any(output==p or output.is_relative_to(p) or p.is_relative_to(output) for p in sources):
        raise ValueError('Analysis output must be separate from raw collection directories')
    if output.exists() and any(output.iterdir()):
        raise FileExistsError('Choose a fresh analysis output directory')
    output.mkdir(parents=True,exist_ok=True)
    manifest={'status':'running','created_at':datetime.now(timezone.utc).isoformat(),
              'bootstrap':{'seed':2026,'resamples':10000,'interval':'percentile 95%, marginal'},
              'alpha':.05,'primary_metric':'ari','sources':{},
              'analysis_source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    save_json(output/'analysis_manifest.json',manifest)
    try:
        loaded={}
        for suite,path in zip(['benchmark','ablation'],sources):
            print(f'Validating {suite}: saved metrics, arrays, pairing and checkpoints...',flush=True)
            loaded[suite]=load_and_audit(path,suite)
            data,m,audit,curves,diagnostics,kernels=loaded[suite]
            source_csv=path/'raw_data'/('runs_metrics_raw.csv' if suite=='benchmark' else 'ablation_runs_raw.csv')
            manifest['sources'][suite]={'directory':str(path),'runs':len(data),'source_sha256':m['source_sha256'],
                'manifest_sha256':hashlib.sha256((path/'manifest.json').read_bytes()).hexdigest(),
                'csv_sha256':hashlib.sha256(source_csv.read_bytes()).hexdigest(), 'packages':m.get('packages')}
            audit.to_csv(output/(suite+'_run_audit.csv'),index=False)
            curves.to_csv(output/(suite+'_histories.csv'),index=False)
            summarize(data).to_csv(output/(suite+'_summary.csv'),index=False)
            optimization_summary(data).to_csv(output/(suite+'_optimization.csv'),index=False)
        benchmark,bm,ba,_,_,_=loaded['benchmark']
        ablation,am,aa,_,diagnostics,kernels=loaded['ablation']
        # All ablation samples must match the overlapping benchmark seeds.
        keys=['dataset','seed']
        overlap=aa.drop_duplicates(keys).merge(ba[ba.model.eq(MODELS[-1])],on=keys,suffixes=('_ablation','_benchmark'),validate='one_to_one')
        if len(overlap)!=5*am['arguments']['n_runs'] or any(not overlap[c+'_ablation'].equals(overlap[c+'_benchmark']) for c in ['x_sha256','y_sha256','raw_sha256','initial_sha256']):
            raise ValueError('Cross-suite overlapping samples or initializations disagree')
        print('Computing summaries, paired contrasts and article tables...',flush=True)
        for name,frame in inference(benchmark,ablation).items(): frame.to_csv(output/(name+'.csv'),index=False)
        top_runs(benchmark).to_csv(output/'top_runs.csv',index=False)
        geometry_comparison(benchmark).to_csv(output/'geometry_comparison.csv',index=False)
        category=benchmark.assign(category=np.where(benchmark.dataset.isin(SYNTHETIC),'synthetic','real')).groupby(['category','dataset','model'])[['ari','nmi']].mean().reset_index()
        category.groupby(['category','model'])[['ari','nmi']].mean().to_csv(output/'category_macro_means.csv')
        specs=ba.groupby('dataset').agg(n_min=('n','min'),n_max=('n','max'),d_original=('d_original','first'),d_used=('d_used','first'),
            qubits=('qubits','first'),clusters=('clusters','first'),classes_present_min=('classes_present','min'),classes_present_max=('classes_present','max'),pca=('pca','first')).reset_index()
        specs.to_csv(output/'dataset_specs.csv',index=False)
        if diagnostics.empty or set(diagnostics.model)!=set(FULL):
            raise ValueError('Full variant gradient diagnostics are required')
        diagnostics.to_csv(output/'gradient_diagnostics.csv',index=False)
        columns=['rec','dist_unweighted','dist_weighted','grad_rec_norm','grad_dist_weighted_norm','grad_active_norm','grad_cosine','weight_displacement']
        checkpoints=diagnostics[diagnostics.is_checkpoint].copy()
        checkpoints.groupby(['dataset','model'])[columns].mean().reset_index().to_csv(output/'gradient_checkpoints.csv',index=False)
        # Average within a run before aggregating runs: long trajectories get no extra weight.
        per_run=diagnostics.groupby(['dataset','model','seed'])[columns].mean().reset_index()
        per_run.to_csv(output/'gradient_run_means.csv',index=False)
        per_run.groupby(['dataset','model'])[columns].mean().reset_index().to_csv(output/'gradient_summary.csv',index=False)
        kernels.to_csv(output/'kernel_runs.csv',index=False)
        kernels.groupby(['dataset','model']).mean(numeric_only=True).drop(columns='seed').reset_index().to_csv(output/'kernel_summary.csv',index=False)
        # Diagnose identical ARIs without assuming identical kernels or partitions.
        equality=[]
        for (dataset,seed),g in ablation.groupby(['dataset','seed']):
            g=g.set_index('model')
            for a,b in [('uqkl_rec_only','uqkl_untrained'),('uqkl_euc','uqkl_euc_dist_only'),('uqkl_geo','uqkl_geo_dist_only')]:
                with np.load(sources[1]/'runs'/g.loc[a,'run_path']/'arrays.npz') as left, np.load(sources[1]/'runs'/g.loc[b,'run_path']/'arrays.npz') as right:
                    equality.append(dict(dataset=dataset,seed=seed,a=a,b=b,ari_delta=g.loc[a,'ari']-g.loc[b,'ari'],
                        partition_ari=adjusted_rand_score(left['labels'],right['labels']),
                        kernel_max_abs_difference=np.max(np.abs(left['kernel']-right['kernel'])),
                        weights_l2_difference=np.linalg.norm(left['weights']-right['weights']),best_epoch_a=g.loc[a,'best_epoch']))
        pd.DataFrame(equality).to_csv(output/'ablation_equivalence_diagnostics.csv',index=False)
        render_tables(output,output/'tables',verify=False)
        report='''# Article artifacts\n\nGenerated offline from validated saved predictions; no retraining.\n\n- Benchmark: 3,360 runs, 16 datasets, 7 models, 30 seeds.\n- Ablation: 300 runs, 5 datasets, 6 scenarios, 10 seeds.\n- Primary inference: dataset means, all 16 datasets; 11 Holm contrasts.\n- Real/synthetic subsets: secondary, separate families of 11.\n- Ablation: paired seeds within dataset; one family of 30 Holm contrasts.\n- Wilcoxon: exact conditional enumeration of signs, average tied ranks, zero differences discarded, bilateral. All-zero differences: p=1.\n- Bootstrap: 10,000 paired resamples, seed 2026, marginal percentile 95% intervals.\n- NMI, tops, geometry per dataset and internal metrics are descriptive.\n- Tops select maximal ARI then lowest seed; all other metrics from that run.\n- Ablation time includes diagnostics; time excluding diagnostics is only a subtraction estimate.\n- Gradient means average within run first. Cosines undefined for zero gradients remain missing.\n- Same seeds across suites are not independent replications.\n- With 10 pairs, the smallest two-sided exact Wilcoxon p is 2/1024 = 0.001953125. This exceeds 0.05/30, so none of the 30 ablation contrasts can reject under this Holm family at alpha=0.05. Interpret effect sizes and intervals; no post-hoc change of test or family is applied.\n- Tables are standalone longtable fragments (requires longtable and UTF-8); CSV companions retain numeric precision. Wide tables may require landscape formatting at manuscript integration. No files in paper/ were overwritten.\n\nRun audits preserve paths and data hashes. Source manifests retain the collected code hashes; differing hashes between suites are recorded, not erased. New scientific conclusions require interpretation of these artifacts.\n'''
        n_ablation = am['arguments']['n_runs']
        if n_ablation == 30:
            report = report.replace('300 runs, 5 datasets, 6 scenarios, 10 seeds', '900 runs, 5 datasets, 6 scenarios, 30 seeds')
            report = '\n'.join(line for line in report.split('\n') if not line.startswith('- With 10 pairs'))
        report = report.replace('exact conditional enumeration of signs', 'exact conditional sign distribution via rank-sum dynamic programming')
        (output/'README.md').write_text(report)
        from importlib.metadata import version
        manifest.update(status='complete',validated_runs=len(benchmark)+len(ablation),
                        packages={p:version(p) for p in ['numpy','pandas','scipy','scikit-learn']})
        manifest['outputs_sha256']={str(p.relative_to(output)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(output.rglob('*')) if p.is_file() and p.name!='analysis_manifest.json'}
        save_json(output/'analysis_manifest.json',manifest)
        return manifest
    except Exception as error:
        manifest.update(status='failed',error=str(error));save_json(output/'analysis_manifest.json',manifest)
        raise
