"""
Validate that Spark can read Delta tables correctly.
"""

from app.spark.session import get_spark_session
from app.core.paths import DELTA_BASE


def main() -> None:
    spark = get_spark_session()

    delta_path = DELTA_BASE / "nuclear_outages"

    print(f"Delta path resolved to: {delta_path}")

    df = spark.read.format("delta").load(str(delta_path))

    print("Schema:")
    df.printSchema()

    print("Row count:")
    print(df.count())

    print("Sample rows:")
    df.show(5, truncate=False)

    spark.stop()


if __name__ == "__main__":
    main()
