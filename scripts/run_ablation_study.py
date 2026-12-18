"""Compatibility alias for archived CLI; new experiments use run_ablation.py."""
import sys
from importlib import import_module
sys.modules[__name__]=import_module('backup.scripts.run_ablation_study')
