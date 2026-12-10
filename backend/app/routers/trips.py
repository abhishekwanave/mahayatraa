"""Smart Trip Planner, My Trips, and Budget Calculator API routes."""

from datetime import datetime, timedelta
import uuid
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.dependencies import ensure_trip_access, get_current_user
from app.database import get_db
from app.models import (
    Destination,
    ItineraryItem,
    Trip,
    TripBudget,
    TripDestination,
    User,
)
from app.schemas.trip import (
    BudgetBreakdownOut,
    ItineraryItemOut,
    TripDestinationOut,
    TripGenerateRequest,
    TripOut,
    TripUpdateRequest,
)
from app.services.budget_calculator import calculate_trip_budget
from app.services.checklist_service import attach_templates_to_trip
from app.services.trip_planner import estimate_trip_distance_km, generate_daywise_itinerary

router = APIRouter(prefix="/api/trips", tags=["Trips"])


def _compute_end_date(start_date: str, duration_days: int) -> str:
    dt = datetime.strptime(start_date, "%Y-%m-%d")
    end_dt = dt + timedelta(days=max(0, duration_days - 1))
    return end_dt.strftime("%Y-%m-%d")


def _trip_to_out(trip: Trip) -> TripOut:
    actual_spent = round(sum(e.amount_inr for e in trip.expenses), 2)
    budget_out = None
    if trip.budget:
        budget_out = BudgetBreakdownOut(
            transportation_inr=trip.budget.transportation_inr,
            accommodation_inr=trip.budget.accommodation_inr,
            food_inr=trip.budget.food_inr,
            entry_fees_inr=trip.budget.entry_fees_inr,
            activities_inr=trip.budget.activities_inr,
            miscellaneous_inr=trip.budget.miscellaneous_inr,
            total_estimated_inr=trip.budget.total_estimated_inr,
            per_person_inr=trip.budget.per_person_inr,
            actual_spent_inr=actual_spent,
            remaining_budget_inr=round(
                (trip.available_budget_inr if trip.available_budget_inr > 0 else trip.budget.total_estimated_inr)
                - actual_spent,
                2,
            ),
            breakdown_metadata=trip.budget.breakdown_metadata_json or {},
        )

    dests_out = [
        TripDestinationOut(
            destination_id=td.destination_id,
            name=td.destination.name,
            district=td.destination.district,
            category_id=td.destination.category_id,
            order_index=td.order_index,
        )
        for td in trip.destinations
    ]

    itin_out = [
        ItineraryItemOut(
            id=item.id,
            day_number=item.day_number,
            order_index=item.order_index,
            destination_id=item.destination_id,
            destination_name=item.destination.name if item.destination else "",
            title=item.title,
            activity_type=item.activity_type,
            time_slot=item.time_slot,
            duration_hours=item.duration_hours,
            notes=item.notes,
        )
        for item in trip.itinerary_items
    ]

    return TripOut(
        id=trip.id,
        title=trip.title,
        starting_location=trip.starting_location,
        start_date=trip.start_date,
        end_date=trip.end_date,
        duration_days=trip.duration_days,
        travellers_count=trip.travellers_count,
        travel_mode=trip.travel_mode,
        preference_tier=trip.preference_tier,
        interests=trip.interests_json or [],
        available_budget_inr=trip.available_budget_inr,
        distance_estimate_km=trip.distance_estimate_km,
        status=trip.status,
        notes=trip.notes,
        created_at=trip.created_at,
        updated_at=trip.updated_at,
        destinations=dests_out,
        itinerary_items=itin_out,
        budget=budget_out,
    )


def _load_ordered_destinations(db: Session, destination_ids: list[str]) -> list[Destination]:
    dest_map = {d.id: d for d in db.query(Destination).filter(Destination.id.in_(destination_ids)).all()}
    ordered = []
    for did in destination_ids:
        if did not in dest_map:
            raise HTTPException(status_code=404, detail=f"Destination '{did}' not found.")
        if dest_map[did] not in ordered:
            ordered.append(dest_map[did])
    return ordered


@router.post("/preview")
def preview_trip_plan(payload: TripGenerateRequest, db: Session = Depends(get_db)):
    """Generate a preview itinerary and budget breakdown without saving to SQLite."""
    destinations = _load_ordered_destinations(db, payload.destination_ids)
    dist_km, dist_src = estimate_trip_distance_km(
        payload.starting_location, destinations, payload.distance_estimate_km
    )
    itinerary = generate_daywise_itinerary(
        starting_location=payload.starting_location,
        start_date_str=payload.start_date,
        duration_days=payload.duration_days,
        destinations=destinations,
        interests=payload.interests,
        preference_tier=payload.preference_tier,
    )
    budget = calculate_trip_budget(
        destinations=destinations,
        duration_days=payload.duration_days,
        travellers_count=payload.travellers_count,
        travel_mode=payload.travel_mode,
        preference_tier=payload.preference_tier,
        distance_km=dist_km,
        distance_source=dist_src,
        itinerary_items=itinerary,
        available_budget_inr=payload.available_budget_inr,
    )
    return {
        "end_date": _compute_end_date(payload.start_date, payload.duration_days),
        "distance_estimate_km": dist_km,
        "distance_source": dist_src,
        "itinerary_items": itinerary,
        "budget": budget,
    }


@router.post("", response_model=TripOut, status_code=201)
def create_and_save_trip(
    payload: TripGenerateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Generate and persist a complete trip, itinerary, budget, and default checklist in SQLite."""
    destinations = _load_ordered_destinations(db, payload.destination_ids)
    dist_km, dist_src = estimate_trip_distance_km(
        payload.starting_location, destinations, payload.distance_estimate_km
    )
    itinerary = generate_daywise_itinerary(
        starting_location=payload.starting_location,
        start_date_str=payload.start_date,
        duration_days=payload.duration_days,
        destinations=destinations,
        interests=payload.interests,
        preference_tier=payload.preference_tier,
    )
    budget_data = calculate_trip_budget(
        destinations=destinations,
        duration_days=payload.duration_days,
        travellers_count=payload.travellers_count,
        travel_mode=payload.travel_mode,
        preference_tier=payload.preference_tier,
        distance_km=dist_km,
        distance_source=dist_src,
        itinerary_items=itinerary,
        available_budget_inr=payload.available_budget_inr,
    )

    end_date = _compute_end_date(payload.start_date, payload.duration_days)
    today_str = datetime.now().strftime("%Y-%m-%d")
    status = "completed" if end_date < today_str else "upcoming"

    trip_id = f"trip-{uuid.uuid4().hex[:10]}"
    trip = Trip(
        id=trip_id,
        owner_user_id=current_user.id,
        title=payload.title.strip(),
        starting_location=payload.starting_location.strip(),
        start_date=payload.start_date,
        end_date=end_date,
        duration_days=payload.duration_days,
        travellers_count=payload.travellers_count,
        travel_mode=payload.travel_mode,
        preference_tier=payload.preference_tier,
        interests_json=payload.interests,
        available_budget_inr=payload.available_budget_inr,
        distance_estimate_km=dist_km,
        status=status,
        notes=payload.notes,
    )
    db.add(trip)

    for idx, d in enumerate(destinations):
        db.add(TripDestination(trip_id=trip_id, destination_id=d.id, order_index=idx))

    for item in itinerary:
        db.add(
            ItineraryItem(
                trip_id=trip_id,
                day_number=item["day_number"],
                order_index=item["order_index"],
                destination_id=item["destination_id"],
                title=item["title"],
                activity_type=item["activity_type"],
                time_slot=item["time_slot"],
                duration_hours=item["duration_hours"],
                notes=item["notes"],
            )
        )

    db.add(
        TripBudget(
            trip_id=trip_id,
            transportation_inr=budget_data["transportation_inr"],
            accommodation_inr=budget_data["accommodation_inr"],
            food_inr=budget_data["food_inr"],
            entry_fees_inr=budget_data["entry_fees_inr"],
            activities_inr=budget_data["activities_inr"],
            miscellaneous_inr=budget_data["miscellaneous_inr"],
            total_estimated_inr=budget_data["total_estimated_inr"],
            per_person_inr=budget_data["per_person_inr"],
            breakdown_metadata_json=budget_data["breakdown_metadata"],
        )
    )

    attach_templates_to_trip(db, trip_id, destinations)
    db.commit()
    db.refresh(trip)
    return _trip_to_out(trip)


@router.get("", response_model=list[TripOut])
def list_trips(
    status: str = Query(default="", description="Filter by upcoming, completed, or empty for all"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    q = db.query(Trip)
    if current_user.role != "admin":
        q = q.filter((Trip.owner_user_id == current_user.id) | (Trip.owner_user_id.is_(None)))
    if status:
        q = q.filter(Trip.status == status)
    trips = q.order_by(Trip.start_date.asc()).all()
    return [_trip_to_out(t) for t in trips]


@router.get("/{trip_id}", response_model=TripOut)
def get_trip(
    trip_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    trip = db.get(Trip, trip_id)
    if not trip:
        raise HTTPException(status_code=404, detail=f"Trip '{trip_id}' not found.")
    ensure_trip_access(trip, current_user)
    return _trip_to_out(trip)


@router.put("/{trip_id}", response_model=TripOut)
def update_trip(
    trip_id: str,
    payload: TripUpdateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    trip = db.get(Trip, trip_id)
    if not trip:
        raise HTTPException(status_code=404, detail=f"Trip '{trip_id}' not found.")
    ensure_trip_access(trip, current_user)

    if payload.title is not None:
        trip.title = payload.title.strip()
    if payload.starting_location is not None:
        trip.starting_location = payload.starting_location.strip()
    if payload.start_date is not None:
        trip.start_date = payload.start_date
    if payload.duration_days is not None:
        trip.duration_days = payload.duration_days
    if payload.travellers_count is not None:
        trip.travellers_count = payload.travellers_count
    if payload.travel_mode is not None:
        trip.travel_mode = payload.travel_mode
    if payload.preference_tier is not None:
        trip.preference_tier = payload.preference_tier
    if payload.interests is not None:
        trip.interests_json = payload.interests
    if payload.available_budget_inr is not None:
        trip.available_budget_inr = payload.available_budget_inr
    if payload.status is not None:
        trip.status = payload.status
    if payload.notes is not None:
        trip.notes = payload.notes

    trip.end_date = _compute_end_date(trip.start_date, trip.duration_days)

    if payload.destination_ids is not None:
        destinations = _load_ordered_destinations(db, payload.destination_ids)
        trip.destinations.clear()
        db.flush()
        for idx, d in enumerate(destinations):
            trip.destinations.append(TripDestination(trip_id=trip.id, destination_id=d.id, order_index=idx))
    else:
        destinations = [td.destination for td in trip.destinations]

    if payload.itinerary_items is not None:
        trip.itinerary_items.clear()
        db.flush()
        for item in payload.itinerary_items:
            trip.itinerary_items.append(
                ItineraryItem(
                    trip_id=trip.id,
                    day_number=item.day_number,
                    order_index=item.order_index,
                    destination_id=item.destination_id,
                    title=item.title,
                    activity_type=item.activity_type,
                    time_slot=item.time_slot,
                    duration_hours=item.duration_hours,
                    notes=item.notes,
                )
            )

    # Recalculate budget whenever trip parameters change
    dist_km, dist_src = estimate_trip_distance_km(
        trip.starting_location,
        destinations,
        payload.distance_estimate_km if payload.distance_estimate_km is not None else trip.distance_estimate_km,
    )
    trip.distance_estimate_km = dist_km
    itin_dicts = [
        {"destination_id": i.destination_id, "activity_type": i.activity_type}
        for i in trip.itinerary_items
    ]
    budget_data = calculate_trip_budget(
        destinations=destinations,
        duration_days=trip.duration_days,
        travellers_count=trip.travellers_count,
        travel_mode=trip.travel_mode,
        preference_tier=trip.preference_tier,
        distance_km=dist_km,
        distance_source=dist_src,
        itinerary_items=itin_dicts,
        available_budget_inr=trip.available_budget_inr,
    )
    if trip.budget:
        trip.budget.transportation_inr = budget_data["transportation_inr"]
        trip.budget.accommodation_inr = budget_data["accommodation_inr"]
        trip.budget.food_inr = budget_data["food_inr"]
        trip.budget.entry_fees_inr = budget_data["entry_fees_inr"]
        trip.budget.activities_inr = budget_data["activities_inr"]
        trip.budget.miscellaneous_inr = budget_data["miscellaneous_inr"]
        trip.budget.total_estimated_inr = budget_data["total_estimated_inr"]
        trip.budget.per_person_inr = budget_data["per_person_inr"]
        trip.budget.breakdown_metadata_json = budget_data["breakdown_metadata"]

    db.commit()
    db.refresh(trip)
    return _trip_to_out(trip)


@router.post("/{trip_id}/regenerate", response_model=TripOut)
def regenerate_itinerary(
    trip_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Regenerate the day-wise itinerary and budget for an existing trip from its current parameters."""
    trip = db.get(Trip, trip_id)
    if not trip:
        raise HTTPException(status_code=404, detail=f"Trip '{trip_id}' not found.")
    ensure_trip_access(trip, current_user)

    destinations = [td.destination for td in trip.destinations]
    itinerary = generate_daywise_itinerary(
        starting_location=trip.starting_location,
        start_date_str=trip.start_date,
        duration_days=trip.duration_days,
        destinations=destinations,
        interests=trip.interests_json or [],
        preference_tier=trip.preference_tier,
    )
    trip.itinerary_items.clear()
    db.flush()
    for item in itinerary:
        trip.itinerary_items.append(
            ItineraryItem(
                trip_id=trip.id,
                day_number=item["day_number"],
                order_index=item["order_index"],
                destination_id=item["destination_id"],
                title=item["title"],
                activity_type=item["activity_type"],
                time_slot=item["time_slot"],
                duration_hours=item["duration_hours"],
                notes=item["notes"],
            )
        )
    db.commit()
    db.refresh(trip)
    return _trip_to_out(trip)


@router.post("/{trip_id}/duplicate", response_model=TripOut, status_code=201)
def duplicate_trip(
    trip_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    src = db.get(Trip, trip_id)
    if not src:
        raise HTTPException(status_code=404, detail=f"Trip '{trip_id}' not found.")
    ensure_trip_access(src, current_user)

    new_id = f"trip-{uuid.uuid4().hex[:10]}"
    dup = Trip(
        id=new_id,
        owner_user_id=current_user.id,
        title=f"{src.title} (Copy)",
        starting_location=src.starting_location,
        start_date=src.start_date,
        end_date=src.end_date,
        duration_days=src.duration_days,
        travellers_count=src.travellers_count,
        travel_mode=src.travel_mode,
        preference_tier=src.preference_tier,
        interests_json=list(src.interests_json or []),
        available_budget_inr=src.available_budget_inr,
        distance_estimate_km=src.distance_estimate_km,
        status="upcoming",
        notes=src.notes,
    )
    db.add(dup)

    for td in src.destinations:
        db.add(TripDestination(trip_id=new_id, destination_id=td.destination_id, order_index=td.order_index))

    for item in src.itinerary_items:
        db.add(
            ItineraryItem(
                trip_id=new_id,
                day_number=item.day_number,
                order_index=item.order_index,
                destination_id=item.destination_id,
                title=item.title,
                activity_type=item.activity_type,
                time_slot=item.time_slot,
                duration_hours=item.duration_hours,
                notes=item.notes,
            )
        )

    if src.budget:
        db.add(
            TripBudget(
                trip_id=new_id,
                transportation_inr=src.budget.transportation_inr,
                accommodation_inr=src.budget.accommodation_inr,
                food_inr=src.budget.food_inr,
                entry_fees_inr=src.budget.entry_fees_inr,
                activities_inr=src.budget.activities_inr,
                miscellaneous_inr=src.budget.miscellaneous_inr,
                total_estimated_inr=src.budget.total_estimated_inr,
                per_person_inr=src.budget.per_person_inr,
                breakdown_metadata_json=dict(src.budget.breakdown_metadata_json or {}),
            )
        )

    destinations = [td.destination for td in src.destinations]
    attach_templates_to_trip(db, new_id, destinations)
    db.commit()
    db.refresh(dup)
    return _trip_to_out(dup)


@router.delete("/{trip_id}")
def delete_trip(
    trip_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    trip = db.get(Trip, trip_id)
    if not trip:
        raise HTTPException(status_code=404, detail=f"Trip '{trip_id}' not found.")
    ensure_trip_access(trip, current_user)
    db.delete(trip)
    db.commit()
    return {"deleted": True, "trip_id": trip_id}
