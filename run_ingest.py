#!/usr/bin/env python
"""Simple wrapper to run ingest from project root."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from backend.app.ingest import ingest

if __name__ == "__main__":
    ingest()
