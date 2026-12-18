"""Additional paired WD inference and descriptive one-factor sensitivity analysis."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from src.uqkl.analysis.article import bootstrap_mean, signed_rank, holm
from src.uqkl.experiments.suite import historical_index, find_match, make_tasks, completed, write_json

def analyze(root,output):
    if output.exists() and any(output.iterdir()):raise FileExistsError('Choose a fresh supplementary analysis output')
    output.mkdir(parents=True,exist_ok=True);summary=[]
    for block in ['weight_decay','gamma','neighbors','depth']:
        directory=root/block;mp=directory/'manifest.json'
        if not mp.exists():raise ValueError(f'Missing block {block}; collect it or use --core-only')
        manifest=json.loads(mp.read_text());tasks=make_tasks(manifest['plan'])
        if manifest['status']!='complete' or not all(completed(directory/'runs'/t['id'],t) for t in tasks):raise ValueError(f'Incomplete or invalid block {block}')
        d=pd.read_csv(directory/'runs_metrics.csv');groups=['dataset','model']+[{'gamma':'gamma','neighbors':'b_neighbors','depth':'layers'}.get(block,'weight_decay')]
        s=d.groupby(groups).agg(n=('ari','size'),ari_mean=('ari','mean'),ari_std=('ari','std'),nmi_mean=('nmi','mean'),best_loss_mean=('best_loss','mean'),epochs_mean=('stopped_epoch','mean')).reset_index();s.to_csv(output/f'{block}_summary.csv',index=False)
        summary.append(dict(block=block,runs=len(d)))
        if block=='weight_decay':
            index=historical_index(manifest['plan']);pairs=[]
            for task in tasks:
                reference={'model':task['model'],'config':{**task['config'],'weight_decay':.01}}
                e=find_match(reference,index)
                if e is None:raise ValueError('Missing paired WD reference')
                r=d[d.task_id==task['id']].iloc[0]
                pairs.append(dict(dataset=r.dataset,model=r.model,seed=int(r.seed),ari_wd0=r.ari,ari_wd001=e['metrics']['ari'],nmi_wd0=r.nmi,nmi_wd001=e['metrics']['nmi'],delta_ari=r.ari-e['metrics']['ari'],delta_nmi=r.nmi-e['metrics']['nmi']))
            pairs=pd.DataFrame(pairs);pairs.to_csv(output/'weight_decay_pairs.csv',index=False)
            for subset,frame in [('all30',pairs),('confirmation25',pairs[pairs.seed>=47])]:
                contrasts=[]
                for (dataset,model),group in frame.groupby(['dataset','model']):
                    differences=group.delta_ari.to_numpy();stat,p,n=signed_rank(differences);lo,hi=bootstrap_mean(differences)
                    contrasts.append(dict(dataset=dataset,model=model,n_pairs=len(group),n_nonzero=n,mean_delta_ari=differences.mean(),ci95_low=lo,ci95_high=hi,statistic=stat,p_raw=p))
                table=pd.DataFrame(contrasts,columns=['dataset','model','n_pairs','n_nonzero','mean_delta_ari','ci95_low','ci95_high','statistic','p_raw']);table['p_holm']=holm(table.p_raw.to_numpy());table.to_csv(output/f'weight_decay_inference_{subset}.csv',index=False)
        else:
            factor=groups[-1];n_datasets=s.dataset.nunique();fig,axes=plt.subplots(1,n_datasets,figsize=(max(5,3.2*n_datasets),3.7),layout='constrained',squeeze=False);axes=axes.ravel()
            for ax,(dataset,g) in zip(axes,s.groupby('dataset')):
                for model,m in g.groupby('model'):
                    ax.errorbar(m[factor],m.ari_mean,yerr=m.ari_std,marker='o',label=model)
                if block=='gamma':ax.set_xscale('log')
                ax.set_title(dataset);ax.set_xlabel(factor);ax.set_ylabel('ARI: média ± desvio')
            axes[-1].legend(fontsize=6);fig.savefig(output/f'{block}.png',dpi=160);plt.close(fig)
            if block=='depth':
                initial=d[d.model=='uqkl_untrained'][['dataset','seed','layers','ari']].rename(columns={'ari':'ari_initial'})
                gains=d[d.model!='uqkl_untrained'].merge(initial,on=['dataset','seed','layers'],validate='many_to_one');gains['delta_ari_training']=gains.ari-gains.ari_initial;gains['n_parameters']=3*gains.n_qubits*gains.layers;gains.to_csv(output/'depth_training_gain.csv',index=False)
    write_json(output/'manifest.json',dict(status='complete',collections=summary,primary_metric='ari',wd_families=['all30:25 contrasts','confirmation25:25 contrasts'],sensitivity_inference='descriptive, no hypothesis tests'))
