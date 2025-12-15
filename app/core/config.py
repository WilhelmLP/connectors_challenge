"""
Central configuration for the application.

Loads environment variables and exposes
configuration values in a single place.
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """
    Application settings loaded from environment variables.
    """

    EIA_API_KEY: str = os.getenv("EIA_API_KEY")
    EIA_BASE_URL: str = os.getenv("EIA_BASE_URL")

    if not EIA_API_KEY:
        raise ValueError("EIA_API_KEY is not set in environment variables")
