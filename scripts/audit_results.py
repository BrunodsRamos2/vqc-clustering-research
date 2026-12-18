"""Checksum/config audit for committed v2 results and optional historical collections."""
import os
os.environ.setdefault('MPLCONFIGDIR','/private/tmp/uqkl-mpl')
from pathlib import Path
import sys,argparse,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.uqkl.experiments.suite import make_tasks,completed,write_json,resolve
from src.uqkl.storage.validation import validate_collection
p=argparse.ArgumentParser();p.add_argument('--root',default='results/article_v2');p.add_argument('--historical',action='store_true');p.add_argument('--allow-incomplete',action='store_true');a=p.parse_args();root=resolve(a.root);reports=[]
for mp in sorted(root.glob('*/manifest.json')):
 if mp.parent.name not in ('benchmark','ablation','weight_decay','gamma','neighbors','depth'):continue
 m=json.loads(mp.read_text());tasks=make_tasks(m['plan']);n=sum(completed(mp.parent/'runs'/t['id'],t) for t in tasks)
 if n!=m['completed_runs']:raise ValueError('Manifest count mismatch')
 if not a.allow_incomplete and n!=len(tasks):raise ValueError(f'Incomplete block {mp.parent.name}')
 reports.append(dict(block=mp.parent.name,completed=n,expected=len(tasks),status=m['status']))
if not reports and not a.historical:raise ValueError('No collections found')
if a.historical:
 for name in ['benchmark','ablation']:reports.append(validate_collection(resolve('results/uqkl_euc_geo_v1')/name))
write_json(root/'validation/audit.json',dict(status='passed',collections=reports));print(json.dumps(reports,indent=2))
