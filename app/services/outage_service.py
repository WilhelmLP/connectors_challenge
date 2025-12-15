"""
Service layer for outage data access.
"""

from typing import List, Optional
from pyspark.sql import DataFrame
from pyspark.sql.functions import col

from app.spark.session import get_spark_session


class OutageService:
    """
    Service to query outage data from Delta Lake.
    """

    def __init__(self, delta_path: str) -> None:
        self.spark = get_spark_session()
        self.delta_path = delta_path

    def read_delta(self) -> DataFrame:
        """
        Read Delta table into Spark DataFrame.
        """
        return self.spark.read.format("delta").load(self.delta_path)

    def get_outages(
        self,
        facility: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        limit: int = 100
    ) -> List[dict]:
        """
        Query outage data with optional filters.

        Returns:
            list: Filtered outage records.
        """
        df = self.read_delta()

        if facility:
            df = df.filter(col("facility") == facility)

        if start_date:
            df = df.filter(col("period") >= start_date)

        if end_date:
            df = df.filter(col("period") <= end_date)

        return [
            row.asDict()
            for row in df.limit(limit).toLocalIterator()
        ]
