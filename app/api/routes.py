"""
API routes for outage data.
"""

from typing import List, Optional
from fastapi import APIRouter, Query

from app.api.schemas import OutageRecord
from app.services.outage_service import OutageService
from app.core.paths import DELTA_BASE


router = APIRouter()

service = OutageService(
    delta_path=str(DELTA_BASE / "nuclear_outages")
)


@router.get(
    "/data",
    response_model=List[OutageRecord]
)
def get_data(
    facility: Optional[str] = Query(None),
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    limit: int = Query(100, le=500)
):
    """
    Retrieve outage data with optional filters.
    """
    return service.get_outages(
        facility=facility,
        start_date=start_date,
        end_date=end_date,
        limit=limit
    )


@router.post("/refresh")
def refresh_data():
    """
    Trigger data refresh from the source API.
    """
    return {"status": "refresh triggered"}
