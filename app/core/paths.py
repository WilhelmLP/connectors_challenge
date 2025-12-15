"""
Centralized filesystem paths for the application.

This module avoids relative path issues,
especially when running on Windows.
"""

from pathlib import Path

# Root directory of the project
BASE_DIR = Path(__file__).resolve().parents[2]

# Base directory for Delta tables
DELTA_BASE = BASE_DIR / "app" / "data" / "delta"
