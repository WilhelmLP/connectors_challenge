"""
EIA API Client.

Responsible for handling HTTP communication
with the EIA Open Data API.
"""

from typing import Dict, Any
import requests
from loguru import logger

from app.core.config import Settings


class EIAClient:
    """
    Client to interact with the EIA Open Data API.
    """

    def __init__(self) -> None:
        """
        Initialize the EIA client with base URL and API key.
        """
        self.base_url = Settings.EIA_BASE_URL
        self.api_key = Settings.EIA_API_KEY

    def get( self, endpoint: str, params: Dict[str, Any] | None = None ) -> Dict[str, Any]:
        """
        Perform a GET request to the EIA API.

        Args:
            endpoint (str): API endpoint path.
            params (dict): Query parameters.

        Returns:
            dict: JSON response from the API.

        Raises:
            RuntimeError: If the request fails.
        """
        if params is None:
            params = {}

        params["api_key"] = self.api_key
        url = f"{self.base_url}{endpoint}"

        logger.info(f"Requesting URL: {url}")

        try:
            response = requests.get(url, params=params, timeout=30)
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as exc:
            logger.error(f"Request failed: {exc}")
            raise RuntimeError("Failed to fetch data from EIA API") from exc
