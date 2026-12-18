"""Generate manuscript tables/figures from complete, saved article analyses."""
import os,sys,shutil
os.environ.setdefault('MPLCONFIGDIR','/private/tmp/uqkl-mpl')
from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT));A=ROOT/'results/article_v2/analysis';P=ROOT/'paper'
DS=['moons','circles','blobs','three_circles','pinwheel_2d','varied','iris','wine','breast_cancer','digits','sonar','vehicle','glass','ecoli','ionosphere','parkinsons']
N={'moons':'Moons','circles':'Circles','blobs':'Blobs','three_circles':'Three Circles','pinwheel_2d':'Pinwheel','varied':'Varied','iris':'Iris','wine':'Wine','breast_cancer':'Breast Cancer','digits':'Digits','sonar':'Sonar','vehicle':'Vehicle','glass':'Glass','ecoli':'Ecoli','ionosphere':'Ionosphere','parkinsons':'Parkinsons'}
MODELS=['kernel_kmeans','spectral_knn','spectral_rbf','spectral_geo','ukml_classical','quantum_euclidean','uqvl_ka_geodesic'];HEAD=['Kernel KM','Spec-KNN','Spec-RBF','Spec-Geo','UMKL','UQKL-Euc','UQKL-Geo']
ABL=['uqkl_untrained','uqkl_rec_only','uqkl_euc_dist_only','uqkl_geo_dist_only','uqkl_euc','uqkl_geo'];AH=['Untrained','Rec','Dist-Euc','Dist-Geo','Full-Euc','Full-Geo']
SOURCES={}
def read(path):
 p=A/path;SOURCES[str(p.relative_to(ROOT))]=hashlib.sha256(p.read_bytes()).hexdigest();return pd.read_csv(p)
def table(name,headers,rows,caption,label):
 from scripts.paper_presentation import format_table
 headers,rows,caption=format_table(name,headers,rows,caption)
 text='\\begin{table}[htbp]\n\\centering\n\\caption{'+caption+'}\n\\label{'+label+'}\n\\TableFont\n\\FitTable{%\n\\begin{tabular}{l'+'r'*(len(headers)-1)+'}\n\\toprule\n'+' & '.join(headers)+' \\\\\n\\midrule\n'
 text+=''.join(' & '.join(map(str,row))+' \\\\\n' for row in rows)+'\\bottomrule\n\\end{tabular}}\n\\end{table}\n';(P/'tables'/name).write_text(text.replace('\\TableFont', '\\TableFont\n\\setlength{\\tabcolsep}{6pt}') if name=='current_datasets.tex' else text)
def significance(p):
 if not np.isfinite(p) or not 0 <= p <= 1:raise ValueError(f'Invalid adjusted p-value: {p}')
 return '***' if p < .001 else '**' if p < .01 else '*' if p < .05 else ''
def p_latex(p):
 stars=significance(p)
 if 0 < p < .001:
  mantissa,exponent=f'{p:.2e}'.split('e');value=mantissa+r'\times10^{'+str(int(exponent))+'}'
 else:value=f'{p:.3g}'
 return '$'+('{'+value+'}^{'+stars+'}' if stars else value)+'$'
SIGNIFICANCE_LEGEND=r'Stars use Holm-adjusted values: $^{*}p_{\mathrm{Holm}}<0.05$, $^{**}p_{\mathrm{Holm}}<0.01$, $^{***}p_{\mathrm{Holm}}<0.001$; unmarked contrasts do not meet these thresholds.'
def objective_dynamics():
    """Summarize saved initial gradients; never rerun training or pool epochs."""
    metrics_path = ROOT / 'results/article_v2/ablation/runs_metrics.csv'
    SOURCES[str(metrics_path.relative_to(ROOT))] = hashlib.sha256(metrics_path.read_bytes()).hexdigest()
    metadata = pd.read_csv(metrics_path)
    selected = metadata[metadata.model.isin(['uqkl_euc', 'uqkl_geo'])]
    if len(selected) != 300 or selected.duplicated(['dataset', 'model', 'seed']).any():
        raise ValueError('Expected 300 unique Full ablation runs')
    records = []
    for row in selected.itertuples():
        path = metrics_path.parent / row.run_path / 'diagnostics.csv'
        SOURCES[str(path.relative_to(ROOT))] = hashlib.sha256(path.read_bytes()).hexdigest()
        initial = pd.read_csv(path).query('epoch == 0')
        if len(initial) != 1:
            raise ValueError(f'Expected one initialization diagnostic: {path}')
        item = initial.iloc[0]
        if not np.isfinite(item.grad_dist_weighted_norm) or item.grad_dist_weighted_norm <= 0:
            raise ValueError(f'Undefined gradient ratio: {path}')
        records.append(dict(dataset=row.dataset, model=row.model, seed=row.seed,
                            initial_rec=item.rec, initial_dist_weighted=item.dist_weighted,
                            initial_grad_rec_norm=item.grad_rec_norm,
                            initial_grad_dist_weighted_norm=item.grad_dist_weighted_norm,
                            initial_grad_cosine=item.grad_cosine,
                            initial_gradient_ratio=item.grad_rec_norm / item.grad_dist_weighted_norm))
    runs = pd.DataFrame(records).sort_values(['dataset', 'model', 'seed'])
    runs.to_csv(P / 'supplement/objective_dynamics_runs.csv', index=False)
    summaries = []
    for (dataset, model), group in runs.groupby(['dataset', 'model'], sort=True):
        if len(group) != 30:
            raise ValueError('Expected 30 seeds per dataset/geometry')
        entry = dict(dataset=dataset, model=model, n_seeds=len(group))
        for col in ['initial_rec', 'initial_gradient_ratio', 'initial_grad_cosine']:
            for suffix, quantile in [('q25', .25), ('median', .5), ('q75', .75)]:
                entry[col + '_' + suffix] = group[col].quantile(quantile)
        summaries.append(entry)
    summary = pd.DataFrame(summaries)
    summary.to_csv(P / 'supplement/objective_dynamics_summary.csv', index=False)
    rows = []
    for item in summary.itertuples():
        rows.append([N[item.dataset], 'Euc' if item.model == 'uqkl_euc' else 'Geo', item.n_seeds,
                     f'${item.initial_rec_median:.4f}$', f'${item.initial_gradient_ratio_median:.3g}$',
                     f'$[{item.initial_gradient_ratio_q25:.3g}, {item.initial_gradient_ratio_q75:.3g}]$'])
    table('current_objective_dynamics.tex', ['Dataset', 'Geometry', 'Seeds', '$J_{\\rm rec}(0)$', '$\\rho(0)$', 'IQR of $\\rho(0)$'], rows,
          r'Initialization diagnostics from saved Full runs. Loss and gradient-ratio entries are medians over seeds; IQR is the interquartile range, not a confidence interval. The denominator of $\rho$ uses the gamma-weighted distortion gradient. Optimizer weight decay is excluded. These measurements are descriptive.', 'tab:objective-dynamics')
    datasets = ['moons', 'circles', 'wine', 'breast_cancer', 'digits']
    lookup = summary.set_index(['dataset', 'model'])
    fig, axes = plt.subplots(1, 2, figsize=(6.7, 3.7), layout='constrained')
    for model, offset, color, marker, label in [('uqkl_euc', -.08, '#2166ac', 'o', 'Euc'), ('uqkl_geo', .08, '#b35806', 's', 'Geo')]:
        sub = lookup.loc[[(ds, model) for ds in datasets]]
        for axis, field in zip(axes, ['initial_rec', 'initial_gradient_ratio']):
            med = sub[field + '_median'].to_numpy()
            lo = sub[field + '_q25'].to_numpy()
            hi = sub[field + '_q75'].to_numpy()
            axis.errorbar(np.arange(5) + offset, med, yerr=[med - lo, hi - med],
                          fmt=marker, color=color, label=label, capsize=3, markersize=4)
    for axis in axes:
        axis.set_yscale('log')
        axis.set_xticks(range(5), [N[ds] for ds in datasets], rotation=35, ha='right', fontsize=9)
        axis.grid(axis='y', alpha=.18)
    axes[0].set_ylabel(r'$J_{\rm rec}(\theta_0)$')
    axes[1].set_ylabel(r'$\rho(\theta_0)$: gradient-norm ratio')
    axes[1].axhline(1, color='gray', ls='--', lw=1)
    axes[0].set_title('Initial reconstruction loss', fontsize=10)
    axes[1].set_title('Initial component balance', fontsize=10)
    axes[0].legend(fontsize=9)
    fig.savefig(P / 'figures/current_objective_dynamics.pdf')
    plt.close(fig)

def pipeline_figure():
    from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
    fig, ax = plt.subplots(figsize=(6.7, 6.7))
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis('off')
    boxes = [
        (.80, .16, '#edf4eb', '1  Fixed classical geometry',
         'Preprocessed inputs $X$; neighbor mask $B$ ($b=5$)\nSquared Euclidean or graph-geodesic distances\nScale once to $\\overline{M}$; keep $B$ and $\\overline{M}$ fixed'),
        (.58, .16, '#eaf2fa', '2  Trainable quantum fidelity kernel',
         '$q$ qubits; $L$ layers of feature rotations and CNOTs\n$\\theta_0=0.5\\,\\mathcal{N}(0,I)$; prepare $S(\\theta)$\n$K_\\theta=|SS^\\dagger|^{\\circ 2}$ in ideal simulation'),
        (.32, .20, '#fff3df', '3  Continuous training and checkpoint selection',
         'Masked row normalization $W$; local $J_{\\rm rec}$\nAll-pairs geometric penalty $J_{\\rm dist}$\n$J=J_{\\rm rec}+\\gamma J_{\\rm dist}$; backpropagation\nCoupled Adam decay; loss-based stopping and checkpoint'),
        (.08, .18, '#edf4eb', '4  Classical partition and separate evaluation',
         'Best affinity $K_\\star$; normalized graph Laplacian\n$c$ smallest-eigenvalue vectors; degree rescaling\nK-Means assigns $c$ clusters\nReference labels are used only to evaluate assignments')]
    for y, height, color, title, body in boxes:
        ax.add_patch(FancyBboxPatch((.035, y), .81, height, boxstyle='round,pad=0.008',
                                   facecolor=color, edgecolor='#465563', linewidth=1))
        ax.text(.44, y + height - .028, title, ha='center', va='center', fontsize=11, weight='bold')
        ax.text(.44, y + height / 2 - .018, body, ha='center', va='center', fontsize=10, linespacing=1.45)
    for start, end in [(.795, .747), (.575, .529), (.314, .268)]:
        ax.add_patch(FancyArrowPatch((.44, start), (.44, end), arrowstyle='-|>', mutation_scale=15,
                                    linewidth=1.1, color='#465563'))
    ax.plot([.853, .925, .925], [.415, .415, .66], color='#2166ac', lw=1.4)
    ax.add_patch(FancyArrowPatch((.925, .66), (.853, .66), arrowstyle='-|>', mutation_scale=15,
                                linewidth=1.4, color='#2166ac'))
    ax.text(.962, .535, 'Update circuit parameters', rotation=90, ha='center', va='center', fontsize=10, color='#2166ac')
    fig.subplots_adjust(left=.01, right=.98, top=.99, bottom=.01)
    fig.savefig(P / 'figures/current_pipeline.pdf')
    fig.savefig(P / 'figures/current_pipeline.png', dpi=180)
    plt.close(fig)

def main():
 for name in ['core/analysis_manifest.json','supplement/manifest.json']:
  if json.loads((A/name).read_text())['status']!='complete':raise ValueError('Incomplete analysis')
 d=read('core/dataset_specs.csv').set_index('dataset');rows=[]
 for ds in DS:
  r=d.loc[ds];rows.append([N[ds],int(r.n_min),int(r.d_original),int(r.d_used),int(r.qubits),int(r.clusters),'Yes' if r.pca else 'No'])
 table('current_datasets.tex',['Dataset','$N$','$D$','$d$','$q$','$c$','PCA'],rows,'Effective dataset specifications. $D$ and $d$ are the original and used dimensions; $c$ is the supplied cluster count. Ecoli subsamples contain seven or eight observed classes although $c=8$.','tab:datasets')
 b=read('core/benchmark_summary.csv');b=b[b.metric=='ari'].set_index(['dataset','model']);rows=[]
 for ds in DS:
  rows.append([N[ds]]+[f"${b.loc[(ds,m),'mean']:.3f} \\pm {b.loc[(ds,m),'std']:.3f}$" for m in MODELS])
 rows.append(['Macro mean']+[f"{b.xs(m,level='model')['mean'].mean():.3f}" for m in MODELS])
 table('current_benchmark.tex',['Dataset',*HEAD],rows,'ARI mean and sample standard deviation over 30 seeds. Macro means weight each dataset equally. Descriptive ordering does not establish statistical superiority.','tab:benchmark')
 a=read('core/ablation_summary.csv');a=a[a.metric=='ari'].set_index(['dataset','model']);focused=['moons','circles','wine','breast_cancer','digits'];rows=[]
 for ds in focused:rows.append([N[ds]]+[f"${a.loc[(ds,m),'mean']:.3f} \\pm {a.loc[(ds,m),'std']:.3f}$" for m in ABL])
 table('current_ablation.tex',['Dataset',*AH],rows,'Component ablation: ARI over 30 paired seeds, with weight decay 0.01. The six scenarios share data and initialization.','tab:ablation')
 wd=read('supplement/weight_decay_pairs.csv');inf=read('supplement/weight_decay_inference_all30.csv').set_index(['dataset','model']);rows=[]
 for ds in focused:
  row=[N[ds]]
  for m in ['uqkl_euc','uqkl_geo']:
   g=wd[(wd.dataset==ds)&(wd.model==m)];r=inf.loc[(ds,m)];row.extend([f'{g.ari_wd001.mean():.3f}',f'{g.ari_wd0.mean():.3f}',f"${r.mean_delta_ari:+.3f}"+('^{'+significance(r.p_holm)+'}' if significance(r.p_holm) else '')+'$'])
  rows.append(row)
 table('current_wd.tex',['Dataset','Euc WD .01','Euc WD 0','$\\Delta$','Geo WD .01','Geo WD 0','$\\Delta$'],rows,'Full-objective ARI with and without weight decay. $\\Delta$ is WD 0 minus WD 0.01; Holm correction uses the 25-comparison weight-decay family. '+SIGNIFICANCE_LEGEND,'tab:wd')
 for scope,filename,models in [('benchmark','core/benchmark_contrasts.csv',None),('ablation','core/ablation_contrasts.csv',None),('wd','supplement/weight_decay_inference_all30.csv',None)]:
  t=read(filename)
  if scope=='benchmark':t=t[t.scope=='all']
  rows=[];names=dict(zip(MODELS,HEAD));names.update(dict(zip(ABL,AH)))
  for r in t.itertuples():
   if scope=='wd':row=[N[r.dataset],names[r.model],f'{r.mean_delta_ari:+.3f}',f'[{r.ci95_low:+.3f}, {r.ci95_high:+.3f}]',p_latex(r.p_holm)]
   else:row=[N[r.dataset] if scope=='ablation' else 'All',names[r.a]+' vs '+names[r.b],f'{r.delta_ari:+.3f}',f'[{r.ci95_low:+.3f}, {r.ci95_high:+.3f}]',p_latex(r.p_holm)]
   rows.append(row)
  table(f'current_{scope}_contrasts.tex',['Dataset','Contrast','$\\Delta$ ARI','95\\% CI','$p_{\\mathrm{Holm}}$'],rows,'Paired ARI contrasts. Intervals are marginal percentile bootstrap intervals, not simultaneous confidence intervals. '+('WD 0 minus WD 0.01.' if scope=='wd' else 'First condition minus second condition.')+' '+SIGNIFICANCE_LEGEND,f'tab:{scope}-contrasts')
 g=read('core/geometry_comparison.csv');g=g[g.metric=='ari'].set_index('dataset').loc[DS]
 plt.rcParams.update({'font.size':10})
 fig,ax=plt.subplots(figsize=(6.7,5.6),layout='constrained');y=np.arange(len(DS));ax.errorbar(g.delta_geo_minus_euc,y,xerr=[g.delta_geo_minus_euc-g.ci95_low,g.ci95_high-g.delta_geo_minus_euc],fmt='o',color='#2166ac',capsize=3);ax.axvline(0,color='gray',lw=1);ax.set_yticks(y,[N[d] for d in DS]);ax.invert_yaxis();ax.set_xlabel('ARI difference: UQKL-Geo minus UQKL-Euc');fig.savefig(P/'figures/current_geometry.pdf');plt.close(fig)
 for block,factor in [('gamma','gamma'),('neighbors','b_neighbors'),('depth','layers')]:
  t=read(f'supplement/{block}_summary.csv');t=t[t.model!='uqkl_untrained'];matrix=t.pivot(index=['dataset','model'],columns=factor,values='ari_mean');order=[(d,m) for d in focused for m in ['uqkl_euc','uqkl_geo']];matrix=matrix.loc[order]
  fig,ax=plt.subplots(figsize=(6.7,5.4),layout='constrained');im=ax.imshow(matrix,vmin=0,vmax=1,cmap='viridis',aspect='auto');ax.set_yticks(range(10),[N[d]+' / '+('Euc' if m=='uqkl_euc' else 'Geo') for d,m in order]);ax.set_xticks(range(len(matrix.columns)),[f'{x:g}' for x in matrix.columns]);ax.set_xlabel({'gamma':'Gamma','neighbors':'Number of neighbors','depth':'Circuit layers'}[block]);fig.colorbar(im,ax=ax,label='Mean ARI (10 seeds)')
  for y in range(10):
   for x in range(len(matrix.columns)):ax.text(x,y,f'{matrix.iloc[y,x]:.2f}',ha='center',va='center',color='black' if matrix.iloc[y,x]>.6 else 'white',fontsize=9)
  fig.savefig(P/f'figures/current_{block}.pdf');plt.close(fig)
 objective_dynamics()
 from scripts.paper_presentation import compact_figures
 compact_figures()
 shutil.copy2(P/'figures/current_objective_dynamics.pdf',P/'supplement/current_objective_dynamics.pdf')
 SOURCES['scripts/paper_presentation.py']=hashlib.sha256((ROOT/'scripts/paper_presentation.py').read_bytes()).hexdigest()
 write={'status':'complete','sources_sha256':SOURCES,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'note':'Tables/figures generated from saved complete analyses; no retraining.'};(P/'results_provenance.json').write_text(json.dumps(write,indent=2)+'\n')
 print('Generated manuscript tables, analytical figures and compact publication panels.')
if __name__=='__main__':main()
