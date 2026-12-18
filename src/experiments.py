"""Compatibility import; implementation lives in src.uqkl.experiments.collection."""
import sys
from importlib import import_module
sys.modules[__name__]=import_module("src.uqkl.experiments.collection")
