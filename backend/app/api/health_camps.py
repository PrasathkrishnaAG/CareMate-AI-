import math
import urllib.parse
from datetime import date, timedelta
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from backend.app.core.database import get_db
from backend.app.models.health_camp import HealthCamp
from backend.app.schemas.health_camp import HealthCampResponse

router = APIRouter(prefix="/health-camps", tags=["Diabetic Health Camps Locator"])

def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Computes great circle distance between two points in km."""
    R = 6371.0 # Earth radius in kilometers
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat / 2) ** 2 +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) *
         math.sin(dlon / 2) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return round(R * c, 1)

@router.get("/", response_model=List[HealthCampResponse])
def get_health_camps(
    lat: Optional[float] = Query(None, description="Patient latitude"),
    lon: Optional[float] = Query(None, description="Patient longitude"),
    db: Session = Depends(get_db)
):
    camps = db.query(HealthCamp).all()
    results = []
    today = date.today()

    # Default to Vellore coordinates (VIT area: 12.9716, 79.1588) if not provided
    ref_lat = lat if lat is not None else 12.9716
    ref_lon = lon if lon is not None else 79.1588

    # Default offset schedule if camps are in the past
    rolling_offsets = [(2, 4), (5, 7), (9, 11), (13, 15), (18, 20)]

    for idx, c in enumerate(camps):
        # Auto-update dates to be perpetually upcoming if they are expired
        if c.endDate < today or c.startDate < today:
            start_off, end_off = rolling_offsets[idx % len(rolling_offsets)]
            c.startDate = today + timedelta(days=start_off)
            c.endDate = today + timedelta(days=end_off)
            db.commit()

        dist = None
        if c.latitude and c.longitude:
            dist = haversine_distance(ref_lat, ref_lon, c.latitude, c.longitude)

        # Generate Google Maps Navigation and Search URLs
        if c.latitude and c.longitude:
            directions_url = f"https://www.google.com/maps/dir/?api=1&destination={c.latitude},{c.longitude}"
            maps_url = f"https://www.google.com/maps/search/?api=1&query={c.latitude},{c.longitude}"
        else:
            encoded_loc = urllib.parse.quote_plus(c.location)
            directions_url = f"https://www.google.com/maps/dir/?api=1&destination={encoded_loc}"
            maps_url = f"https://www.google.com/maps/search/?api=1&query={encoded_loc}"

        # Generate human-readable upcoming status badge
        days_until_start = (c.startDate - today).days
        if c.startDate <= today <= c.endDate:
            upcoming_badge = "Active Today"
        elif days_until_start == 1:
            upcoming_badge = "Starts Tomorrow"
        elif days_until_start > 1:
            upcoming_badge = f"Starts in {days_until_start} Days"
        else:
            upcoming_badge = "Upcoming"

        results.append(HealthCampResponse(
            campId=c.campId,
            name=c.name,
            location=c.location,
            latitude=c.latitude,
            longitude=c.longitude,
            startDate=c.startDate,
            endDate=c.endDate,
            description=c.description,
            contact=c.contact,
            organizer=c.organizer,
            distanceKm=dist,
            directionsUrl=directions_url,
            mapsUrl=maps_url,
            upcomingBadge=upcoming_badge
        ))

    # Sort by nearest first
    results.sort(key=lambda x: (x.distanceKm is None, x.distanceKm))
    return results
