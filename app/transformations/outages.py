"""
Transformations for nuclear outage data.
"""

from pyspark.sql import DataFrame
from pyspark.sql.functions import col, to_date


def transform_outages(df: DataFrame) -> DataFrame:
    """
    Clean and type nuclear outage DataFrame.

    Args:
        df (DataFrame): Raw outage DataFrame.

    Returns:
        DataFrame: Transformed DataFrame.
    """

    df = df.withColumn("period", to_date(col("period"), "yyyy-MM-dd"))

    if "capacity" in df.columns:
        df = df.withColumn("capacity", col("capacity").cast("double"))

    if "outage" in df.columns:
        df = df.withColumn("outage", col("outage").cast("double"))

    if "percentOutage" in df.columns:
        df = df.withColumn("percentOutage", col("percentOutage").cast("double"))

    return df
