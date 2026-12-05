"""Expose FastAPI to Vercel's Python runtime.

Local Uvicorn and Vercel both build the application through the shared
factory in ``viridian.api``.
"""

import sys
from pathlib import Path

from viridian.api.application import create_app

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))


app = create_app()
