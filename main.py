"""
Single Unified Execution Entrypoint for Clustering Research Experiments.
Delegates directly to the statistical benchmark runner (run_statistical_benchmark.py).
"""
import sys
from run_statistical_benchmark import main as run_benchmark_main

if __name__ == "__main__":
    run_benchmark_main(sys.argv[1:])
