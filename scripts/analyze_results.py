"""Rebuild core 30-seed analysis and new supplemental studies offline."""
import os
os.environ.setdefault('MPLCONFIGDIR','/private/tmp/uqkl-mpl')
from pathlib import Path
import sys,argparse,json,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.uqkl.analysis.article import run_analysis
from src.uqkl.analysis.supplement import analyze
from src.uqkl.experiments.suite import resolve
p=argparse.ArgumentParser();p.add_argument('--root',default='results/article_v2');p.add_argument('--historical-root',default='results/uqkl_euc_geo_v1');p.add_argument('--output-dir');p.add_argument('--core-only',action='store_true');p.add_argument('--supplement-only',action='store_true');a=p.parse_args()
if a.core_only and a.supplement_only:p.error('Choose only one analysis scope')
root=resolve(a.root);out=resolve(a.output_dir) if a.output_dir else root/'analysis';historical=resolve(a.historical_root)
if not a.supplement_only:
 core=out/'core';mp=core/'analysis_manifest.json'
 if mp.exists():
  manifest=json.loads(mp.read_text())
  if manifest['status']!='complete':raise ValueError('Existing core analysis incomplete; choose --output-dir')
  from src.uqkl.analysis import article
  if manifest['analysis_source_sha256']!=hashlib.sha256(Path(article.__file__).read_bytes()).hexdigest():raise ValueError('Analysis code changed; choose --output-dir')
  for suite,filename in [('benchmark','runs_metrics_raw.csv'),('ablation','ablation_runs_raw.csv')]:
   source=historical/suite
   for key,path in [('csv_sha256',source/'raw_data'/filename),('manifest_sha256',source/'manifest.json')]:
    if manifest['sources'][suite][key]!=hashlib.sha256(path.read_bytes()).hexdigest():raise ValueError('Core inputs changed; choose --output-dir')
  for name,sha in manifest['outputs_sha256'].items():
   if hashlib.sha256((core/name).read_bytes()).hexdigest()!=sha:raise ValueError('Core output corrupted; choose --output-dir')
  print('Core: existing complete analysis verified and reused')
 else:
  result=run_analysis(historical/'benchmark',historical/'ablation',core);print(f"Core: {result['validated_runs']} validated evaluations")
if not a.core_only:analyze(root,out/'supplement')
print(f'Analysis written to {out}')
