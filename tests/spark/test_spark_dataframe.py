"""
Spark DataFrame creation from full extractor output.
"""

from app.ingestion.extractor import OutageExtractor
from app.spark.session import get_spark_session


def test_spark_dataframe_full() -> None:
    spark = get_spark_session()

    extractor = OutageExtractor(page_size=100)
    records = extractor.fetch_all()

    assert len(records) > 0

    df = spark.createDataFrame(records)

    assert df.count() > 0
    assert len(df.columns) > 0
