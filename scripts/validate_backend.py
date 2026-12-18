import os
os.environ.setdefault('MPLCONFIGDIR','/private/tmp/uqkl-mpl')
from pathlib import Path
import sys,argparse,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.uqkl.quantum.validation import validate
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path('results/article_v2/validation/backend.json'));a=p.parse_args()
print(json.dumps(validate(a.output),indent=2))
