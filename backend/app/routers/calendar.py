"""Travel Calendar API routes — builds calendar events from saved trips and detects overlaps."""

from datetime import datetime
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database import get_db
from app.models import Trip, User

router = APIRouter(prefix="/api/calendar", tags=["Calendar"])


@router.get("/events")
def list_calendar_events(
    month: str = Query(default="", description="Optional YYYY-MM filter"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    q = db.query(Trip)
    if current_user.role != "admin":
        q = q.filter((Trip.owner_user_id == current_user.id) | (Trip.owner_user_id.is_(None)))
    trips = q.order_by(Trip.start_date.asc()).all()
    today_str = datetime.now().strftime("%Y-%m-%d")

    events = []
    for t in trips:
        # Classify event type
        if t.status == "completed" or t.end_date < today_str:
            event_type = "past"
        elif t.start_date <= today_str <= t.end_date:
            event_type = "active"
        else:
            event_type = "upcoming"

        if month and not (t.start_date.startswith(month) or t.end_date.startswith(month)):
            # Also check if trip spans across the requested month
            if not (t.start_date[:7] <= month <= t.end_date[:7]):
                continue

        events.append(
            {
                "trip_id": t.id,
                "title": t.title,
                "start_date": t.start_date,
                "end_date": t.end_date,
                "duration_days": t.duration_days,
                "starting_location": t.starting_location,
                "travellers_count": t.travellers_count,
                "destinations": [td.destination.name for td in t.destinations],
                "event_type": event_type,
                "has_overlap": False,
                "overlapping_trip_ids": [],
            }
        )

    # Detect overlapping trip date ranges
    for i in range(len(events)):
        for j in range(i + 1, len(events)):
            a, b = events[i], events[j]
            if a["start_date"] <= b["end_date"] and b["start_date"] <= a["end_date"]:
                a["has_overlap"] = True
                b["has_overlap"] = True
                a["overlapping_trip_ids"].append(b["trip_id"])
                b["overlapping_trip_ids"].append(a["trip_id"])

    return {"events": events, "total": len(events)}
