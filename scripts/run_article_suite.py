"""Execute the declared grids; analysis is requested explicitly after collection."""
import os
os.environ.setdefault('MPLCONFIGDIR','/private/tmp/uqkl-mpl')
from pathlib import Path
import sys,argparse,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.uqkl.experiments.suite import ROOT,run
p=argparse.ArgumentParser();p.add_argument('--blocks',nargs='+',choices=['benchmark','ablation','weight_decay','gamma','neighbors','depth'],default=['benchmark','ablation','weight_decay','gamma','neighbors','depth']);p.add_argument('--dry-run',action='store_true');p.add_argument('--limit',type=int);p.add_argument('--output-root');a=p.parse_args()
if a.limit is not None and a.limit < 1:p.error('limit must be positive')
for block in a.blocks:
 plan=json.loads((ROOT/f'configs/experiments/{block}.json').read_text())
 if a.output_root:plan['output_root']=a.output_root
 run(plan,dry_run=a.dry_run,limit=a.limit)
