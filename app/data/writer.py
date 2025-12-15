"""
Data writers for Spark DataFrames.
"""

from pyspark.sql import DataFrame


def write_delta(df: DataFrame, path: str) -> None:
    """
    Write a Spark DataFrame to Delta Lake format.

    Args:
        df (DataFrame): Spark DataFrame to write.
        path (str): Destination path.
    """
    (
        df.write
        .format("delta")
        .mode("overwrite")
        .option("overwriteSchema", "true")
        .save(path)
    )
