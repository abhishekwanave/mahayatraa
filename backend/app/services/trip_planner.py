"""Rule-based Smart Trip Planner service."""

from datetime import datetime, timedelta
import json
from app.config import settings
from app.models import Destination


def _load_starting_hubs() -> dict[str, dict]:
    path = settings.DATA_DIR / "trip_planner" / "starting_location_config.json"
    if not path.exists():
        return {}
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    hubs = data.get("reference_hubs", []) if isinstance(data, dict) else []
    return {h["name"].lower(): h for h in hubs if "name" in h}


def estimate_trip_distance_km(
    starting_location: str,
    destinations: list[Destination],
    user_distance_km: float | None = None,
) -> tuple[float, str]:
    """Return (round_trip_distance_km, source_label).
    Uses user-provided distance when given, otherwise a clearly labelled estimate.
    """
    if user_distance_km is not None and user_distance_km > 0:
        return round(float(user_distance_km), 1), "user_provided"

    # Estimate based on nearest hub distances + inter-destination travel
    # If starting location is outside Maharashtra or not a known hub, use a conservative baseline + hub distances
    start_lower = starting_location.strip().lower()
    known_mh_hubs = {
        "mumbai": 150.0,
        "pune": 120.0,
        "nagpur": 250.0,
        "nashik": 140.0,
        "chhatrapati sambhajinagar": 140.0,
        "aurangabad": 140.0,
        "kolhapur": 140.0,
        "satara": 120.0,
        "ratnagiri": 130.0,
        "solapur": 180.0,
        "amravati": 180.0,
    }
    base_leg = 450.0  # Default inter-city estimate for other Indian cities/towns
    for hub_name, leg_km in known_mh_hubs.items():
        if hub_name in start_lower:
            base_leg = leg_km
            break

    hub_hops = sum(max(d.approx_hub_distance_km, 25.0) for d in destinations)
    round_trip_km = round((base_leg * 2) + (hub_hops * 1.5), 1)
    return round_trip_km, "estimated_assumption"


def generate_daywise_itinerary(
    starting_location: str,
    start_date_str: str,
    duration_days: int,
    destinations: list[Destination],
    interests: list[str],
    preference_tier: str = "standard",
) -> list[dict]:
    """Generate a deterministic, non-duplicative day-wise itinerary respecting daily capacity."""
    start_dt = datetime.strptime(start_date_str, "%Y-%m-%d")
    max_hours_per_day = 6.5 if preference_tier == "budget" else (7.5 if preference_tier == "standard" else 6.0)

    # Collect unique attractions across selected destinations
    # Prioritize attractions matching user interests if specified
    interest_set = {i.strip().lower() for i in interests if i.strip()}
    candidate_items: list[dict] = []
    seen_attr_keys: set[str] = set()

    for dest in destinations:
        # Sort attractions so interest-matched ones come first
        attrs = list(dest.attractions)
        if interest_set:
            attrs.sort(
                key=lambda a: (
                    0
                    if any(
                        tag in a.activity_type.lower() or tag in a.name.lower() or tag in a.description.lower()
                        for tag in interest_set
                    )
                    else 1
                )
            )
        for attr in attrs:
            key = f"{dest.id}::{attr.name.strip().lower()}"
            if key in seen_attr_keys:
                continue
            seen_attr_keys.add(key)
            candidate_items.append(
                {
                    "destination_id": dest.id,
                    "destination_name": dest.name,
                    "title": attr.name,
                    "activity_type": attr.activity_type,
                    "duration_hours": min(float(attr.recommended_hours or 1.5), 4.0),
                    "restrictions": dest.restrictions_json or [],
                    "notes": attr.description,
                }
            )

    itinerary: list[dict] = []
    day_hours = {day: 0.0 for day in range(1, duration_days + 1)}
    day_orders = {day: 0 for day in range(1, duration_days + 1)}

    # Day 1: Arrival / Transit from starting location
    first_dest = destinations[0]
    day_orders[1] += 1
    itinerary.append(
        {
            "day_number": 1,
            "order_index": day_orders[1],
            "destination_id": first_dest.id,
            "destination_name": first_dest.name,
            "title": f"Travel from {starting_location} to {first_dest.name} ({first_dest.nearest_hub} hub)",
            "activity_type": "transit",
            "time_slot": "Morning",
            "duration_hours": 2.5 if duration_days > 1 else 1.5,
            "notes": f"Arrive and check in. Local transport: {first_dest.local_info_json.get('local_transport', 'Verify local bus/cab options.')}",
        }
    )
    day_hours[1] += 2.5 if duration_days > 1 else 1.5

    # Distribute attractions across days without exceeding daily capacity
    current_day = 1
    for item in candidate_items:
        dur = item["duration_hours"]
        # Advance day if current day cannot fit this activity
        while current_day < duration_days and (day_hours[current_day] + dur > max_hours_per_day):
            current_day += 1

        # Even on the last day, avoid impossible 12-hour overloads; cap softly
        if day_hours[current_day] + dur > max_hours_per_day + 1.5 and current_day == duration_days:
            # Skip excess low-priority items if trip duration is too short for all attractions
            continue

        day_date = start_dt + timedelta(days=current_day - 1)
        weekday_name = day_date.strftime("%A")
        closure_note = ""
        for rest in item["restrictions"]:
            if weekday_name.lower() in rest.lower() and "closed" in rest.lower():
                closure_note = f" [Note: Check schedule — {rest}]"

        used_before = day_hours[current_day]
        if used_before < 2.5:
            slot = "Morning"
        elif used_before < 5.0:
            slot = "Afternoon"
        else:
            slot = "Evening"

        day_orders[current_day] += 1
        itinerary.append(
            {
                "day_number": current_day,
                "order_index": day_orders[current_day],
                "destination_id": item["destination_id"],
                "destination_name": item["destination_name"],
                "title": item["title"],
                "activity_type": item["activity_type"],
                "time_slot": slot,
                "duration_hours": dur,
                "notes": (item["notes"] + closure_note).strip(),
            }
        )
        day_hours[current_day] += dur

    # If multi-day trip has empty days (more days than attractions), add local exploration/rest
    for day in range(1, duration_days + 1):
        if day_orders[day] == 0:
            dest_idx = min(day - 1, len(destinations) - 1)
            d = destinations[dest_idx]
            day_orders[day] += 1
            itinerary.append(
                {
                    "day_number": day,
                    "order_index": day_orders[day],
                    "destination_id": d.id,
                    "destination_name": d.name,
                    "title": f"Local exploration & leisure around {d.name}",
                    "activity_type": "leisure",
                    "time_slot": "Morning",
                    "duration_hours": 3.0,
                    "notes": f"Explore local markets, cuisine, and scenic spots in {d.district}.",
                }
            )

    # Sort cleanly by day_number, order_index
    itinerary.sort(key=lambda x: (x["day_number"], x["order_index"]))
    return itinerary
