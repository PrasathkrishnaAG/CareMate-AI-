from datetime import date
from typing import Optional
from pydantic import BaseModel

class HealthCampResponse(BaseModel):
    campId: int
    name: str
    location: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    startDate: date
    endDate: date
    description: str
    contact: str
    organizer: str
    distanceKm: Optional[float] = None
    directionsUrl: Optional[str] = None
    mapsUrl: Optional[str] = None
    upcomingBadge: Optional[str] = None

    class Config:
        from_attributes = True
