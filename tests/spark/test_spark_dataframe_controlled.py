"""
Controlled Spark DataFrame creation test.
"""

from app.ingestion.extractor import OutageExtractor
from app.spark.session import get_spark_session


def test_spark_dataframe_controlled() -> None:
    spark = get_spark_session()

    extractor = OutageExtractor(page_size=50)

    response = extractor._fetch_with_retry(offset=0)
    records = response["response"]["data"]

    assert len(records) > 0

    df = spark.createDataFrame(records)

    assert df.count() > 0
    assert len(df.columns) > 0
