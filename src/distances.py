"""Compatibility import; implementation lives in src.uqkl.geometry.distances."""
import sys
from importlib import import_module
sys.modules[__name__]=import_module("src.uqkl.geometry.distances")
