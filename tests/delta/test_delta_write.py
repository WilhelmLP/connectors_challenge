"""
Test Delta Lake write.
"""

import platform
import pytest

from app.ingestion.extractor import OutageExtractor
from app.spark.session import get_spark_session
from app.transformations.outages import transform_outages
from app.data.writer import write_delta


pytestmark = pytest.mark.skipif(
    platform.system() == "Windows",
    reason="Delta Lake relies on Hadoop native IO which is not supported on Windows"
)


def test_delta_write() -> None:
    """
    Validate Delta Lake write using real extracted data.
    """
    spark = get_spark_session()

    extractor = OutageExtractor(page_size=200)

    response = extractor._fetch_with_retry(offset=0)
    records = response["response"]["data"]

    df_raw = spark.createDataFrame(records)
    df_clean = transform_outages(df_raw)

    write_delta(
        df_clean,
        path="app/data/delta/nuclear_outages"
    )

    assert df_clean.count() > 0
