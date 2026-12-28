"""Vercel entry point: exposes the FastAPI app in api/app.py."""

import sys
from pathlib import Path

# import shopassist from src/, so that config.yaml, data/ and web/ are found next to it
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from api.app import app  # noqa: E402

__all__ = ["app"]
