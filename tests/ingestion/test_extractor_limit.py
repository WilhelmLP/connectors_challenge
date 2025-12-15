"""
Controlled pagination test for OutageExtractor.
"""

from app.ingestion.extractor import OutageExtractor


def test_extractor_pagination_limit() -> None:
    extractor = OutageExtractor(page_size=5)

    records = []
    max_pages = 2
    pages_fetched = 0
    offset = 0

    while pages_fetched < max_pages:
        response = extractor._fetch_with_retry(offset)
        data = response["response"]["data"]

        if not data:
            break

        records.extend(data)
        offset += extractor.page_size
        pages_fetched += 1

    assert len(records) > 0

    required_fields = {
        "period",
        "facility",
        "facilityName",
        "generator",
    }

    for record in records:
        assert required_fields.issubset(record.keys())
