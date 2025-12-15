"""
Test EIA API client connectivity.
"""

from app.ingestion.client import EIAClient


def test_eia_client_get() -> None:
    client = EIAClient()

    response = client.get(
        "/nuclear-outages/generator-nuclear-outages/data",
        params={"length": 1}
    )

    assert "response" in response
    assert "data" in response["response"]
    assert isinstance(response["response"]["data"], list)
