"""
Vercel Python WSGI entrypoint for the TORUS Flask application.
"""

import os
import sys
from pathlib import Path

os.environ.setdefault("TORUS_SERVERLESS", "1")

ROOT_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT_DIR / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from server import app  # noqa: E402,F401
