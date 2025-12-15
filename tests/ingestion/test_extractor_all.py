"""
Integration test for OutageExtractor (full fetch).
"""

from app.ingestion.extractor import OutageExtractor


def test_extractor_fetch_all() -> None:
    extractor = OutageExtractor(page_size=10)

    records = extractor.fetch_all()

    assert isinstance(records, list)
    assert len(records) > 0

    required_fields = {
        "period",
        "facility",
        "facilityName",
        "generator",
        "capacity",
        "outage",
        "percentOutage",
    }

    for record in records[:5]:
        assert required_fields.issubset(record.keys())

        for field in required_fields:
            assert record[field] not in (None, "")

        for field in ("capacity", "outage", "percentOutage"):
            if record[field] not in (None, ""):
                float(record[field])
