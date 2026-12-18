"""Execute the benchmark experiment configuration."""
import os
os.environ.setdefault("MPLCONFIGDIR","/private/tmp/uqkl-mpl")
os.environ.setdefault("LOKY_MAX_CPU_COUNT","2")
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.uqkl.experiments.suite import cli
if __name__=='__main__':cli('benchmark')
