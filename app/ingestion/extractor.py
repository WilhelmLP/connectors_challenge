"""
Outage data extractor with pagination and retry logic.
"""

from typing import List, Dict, Any
from time import sleep
from loguru import logger

from app.ingestion.client import EIAClient
from app.ingestion.validator import OutageValidator


class OutageExtractor:
    """
    Extracts nuclear outage data from the EIA API.
    """

    ENDPOINT = "/nuclear-outages/generator-nuclear-outages/data"

    def __init__(self, page_size: int = 1000, max_retries: int = 2) -> None:
        """
        Initialize extractor.

        Args:
            page_size (int): Number of records per page.
            max_retries (int): Retry attempts per request.
        """
        self.client = EIAClient()
        self.page_size = page_size
        self.max_retries = max_retries
        self.logger = logger

    def fetch_all(self) -> List[Dict[str, Any]]:
        """
        Fetch all outage records using safe pagination.

        Returns:
            list: Validated outage records.
        """
        all_records: List[Dict[str, Any]] = []
        offset = 0

        while True:
            self.logger.info(f"Fetching data with offset={offset}")

            response = self._fetch_with_retry(offset)
            data = response["response"]["data"]

            if not data:
                break

            valid_records = [
                record for record in data
                if OutageValidator.validate(record)
            ]

            self.logger.info(
                f"Fetched {len(valid_records)} valid records "
                f"(offset={offset})"
            )

            all_records.extend(valid_records)
            offset += len(data)

        self.logger.success(
            f"Total records fetched: {len(all_records)}"
        )
        return all_records

    def _fetch_with_retry(self, offset: int) -> Dict[str, Any]:
        """
        Fetch data with retry logic.

        Args:
            offset (int): Pagination offset.

        Returns:
            dict: API response.
        """
        for attempt in range(1, self.max_retries + 1):
            try:
                return self.client.get(
                    self.ENDPOINT,
                    params={
                        "offset": offset,
                        "length": self.page_size,
                    }
                )
            except RuntimeError:
                self.logger.warning(
                    f"Attempt {attempt} failed. Retrying..."
                )
                sleep(2)

        raise RuntimeError(
            "Maximum retry attempts reached for API request"
        )
