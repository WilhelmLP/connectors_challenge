"""
Pydantic schemas for API responses.
"""

from typing import Optional
from datetime import date
from pydantic import BaseModel


class OutageRecord(BaseModel):
    facility: str
    facilityName: str
    generator: str
    period: date
    capacity: Optional[float] = None
    outage: Optional[float] = None
    percentOutage: Optional[float] = None
