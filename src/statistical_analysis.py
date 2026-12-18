"""Compatibility import; implementation lives in src.uqkl.analysis.statistics."""
import sys
from importlib import import_module
sys.modules[__name__]=import_module("src.uqkl.analysis.statistics")
