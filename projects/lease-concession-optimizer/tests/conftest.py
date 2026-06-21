"""
pytest configuration — adds the project root to sys.path so that
models, analyzer, utils, prompts are importable from tests without
installing the package.
"""
import os
import sys

# Insert project root (parent of this tests/ dir) at the front of the path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
