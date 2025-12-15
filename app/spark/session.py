"""
Spark session configuration with Delta Lake support
and Windows-compatible filesystem settings.
"""

from pyspark.sql import SparkSession


def get_spark_session() -> SparkSession:
    """
    Create and return a SparkSession configured for Delta Lake
    and safe execution on Windows.
    """
    return (
        SparkSession.builder
        .appName("connectors-engineer")
        .master("local[*]")
        .config(
            "spark.jars.packages",
            "io.delta:delta-spark_2.12:3.1.0"
        )
        .config(
            "spark.sql.extensions",
            "io.delta.sql.DeltaSparkSessionExtension"
        )
        .config(
            "spark.sql.catalog.spark_catalog",
            "org.apache.spark.sql.delta.catalog.DeltaCatalog"
        )
        # windows compatibility settings
        .config(
            "spark.hadoop.io.native.lib.available",
            "false"
        )
        .config(
            "spark.hadoop.fs.file.impl",
            "org.apache.hadoop.fs.LocalFileSystem"
        )
        .config("spark.sql.shuffle.partitions", "4")
        .getOrCreate()
    )
