"""Budget Calculator service — distinguishes verified prices from estimates, never treats missing entry fees as free, and provides pocket-friendly budget analysis & alternatives."""

import json
from app.config import settings
from app.models import Destination


def _load_budget_file(filename: str) -> dict:
    with open(settings.DATA_DIR / "budget" / filename, "r", encoding="utf-8") as f:
        return json.load(f)


def _compute_core_costs(
    destinations: list[Destination],
    duration_days: int,
    travellers_count: int,
    travel_mode: str,
    preference_tier: str,
    distance_km: float,
    itinerary_items: list[dict] | None,
    transport_data: dict,
    accomm_data: dict,
    food_data: dict,
    activity_data: dict,
    misc_data: dict,
) -> dict:
    tier = preference_tier if preference_tier in ("budget", "standard", "premium") else "standard"
    mode = travel_mode if travel_mode in ("train", "bus", "car", "flight_transfer") else "train"

    # 1. Intercity + Local Transportation
    mode_cfg = transport_data.get(mode, transport_data["train"])
    if mode == "flight_transfer":
        per_trip = mode_cfg.get(f"{tier}_per_trip_inr", 5500.0)
        intercity_transport_inr = round(per_trip * 2 * travellers_count, 2)
    elif mode == "car":
        cars_needed = max(1, (travellers_count + 3) // 4)
        rate_per_km = mode_cfg.get(f"{tier}_per_km_inr", 8.0)
        intercity_transport_inr = round(distance_km * rate_per_km * cars_needed, 2)
    else:
        rate_per_km = mode_cfg.get(f"{tier}_per_km_inr", 1.2)
        intercity_transport_inr = round(distance_km * rate_per_km * travellers_count, 2)

    local_daily_per_person = {"budget": 150.0, "standard": 300.0, "premium": 700.0}[tier]
    local_transport_inr = round(duration_days * travellers_count * local_daily_per_person, 2)
    transportation_inr = round(intercity_transport_inr + local_transport_inr, 2)

    # 2. Accommodation (nights = max(0, duration_days - 1); assume 2 travellers per room, or shared dorms for budget)
    nights = max(0, duration_days - 1)
    rooms_needed = max(1, (travellers_count + 1) // 2)
    nightly_rate = accomm_data[tier]["typical_inr"]
    accommodation_inr = round(nights * rooms_needed * nightly_rate, 2)

    # 3. Food
    daily_food = food_data[tier]["daily_inr"]
    food_inr = round(duration_days * travellers_count * daily_food, 2)

    # 4. Entry Fees (NEVER treat unverified as free!)
    verified_entry_total = 0.0
    verified_sites: list[dict] = []
    unverified_sites: list[dict] = []

    for d in destinations:
        ef = d.entry_fee_json or {}
        status = ef.get("verification_status", "unverified")
        if status == "verified" and "indian_adult_inr" in ef:
            fee_per_person = float(ef["indian_adult_inr"])
            site_total = round(fee_per_person * travellers_count, 2)
            verified_entry_total += site_total
            verified_sites.append(
                {
                    "destination_id": d.id,
                    "destination_name": d.name,
                    "indian_adult_inr": fee_per_person,
                    "total_for_group_inr": site_total,
                    "notes": ef.get("notes", ""),
                }
            )
        else:
            unverified_sites.append(
                {
                    "destination_id": d.id,
                    "destination_name": d.name,
                    "fee_policy": ef.get("fee_policy", "check_official_portal"),
                    "notes": ef.get("notes", "Entry fee unavailable/unverified; check official portal before travel."),
                }
            )

    # 5. Activities
    activities_inr = 0.0
    activity_types_counted: set[str] = set()
    if itinerary_items:
        for item in itinerary_items:
            atype = item.get("activity_type", "")
            key = f"{item.get('destination_id')}::{atype}"
            if atype in activity_data and key not in activity_types_counted:
                activity_types_counted.add(key)
                typical = float(activity_data[atype]["typical_inr"])
                if atype == "trekking_guide":
                    activities_inr += typical
                else:
                    activities_inr += typical * travellers_count
    activities_inr = round(activities_inr, 2)

    # 6. Miscellaneous
    daily_misc = misc_data[tier]["daily_inr"]
    miscellaneous_inr = round(duration_days * travellers_count * daily_misc, 2)

    total_estimated = round(
        transportation_inr + accommodation_inr + food_inr + verified_entry_total + activities_inr + miscellaneous_inr,
        2,
    )
    per_person = round(total_estimated / max(1, travellers_count), 2)

    return {
        "transportation_inr": transportation_inr,
        "intercity_transport_inr": intercity_transport_inr,
        "local_transport_inr": local_transport_inr,
        "accommodation_inr": accommodation_inr,
        "food_inr": food_inr,
        "entry_fees_inr": round(verified_entry_total, 2),
        "activities_inr": activities_inr,
        "miscellaneous_inr": miscellaneous_inr,
        "total_estimated_inr": total_estimated,
        "per_person_inr": per_person,
        "nights": nights,
        "rooms_needed": rooms_needed,
        "verified_sites": verified_sites,
        "unverified_sites": unverified_sites,
    }


def calculate_trip_budget(
    destinations: list[Destination],
    duration_days: int,
    travellers_count: int,
    travel_mode: str,
    preference_tier: str,
    distance_km: float,
    distance_source: str,
    itinerary_items: list[dict] | None = None,
    available_budget_inr: float = 0.0,
) -> dict:
    """Compute category-wise budget breakdown with pocket-friendly alternatives & cost-saving recommendations."""
    tier = preference_tier if preference_tier in ("budget", "standard", "premium") else "standard"
    mode = travel_mode if travel_mode in ("train", "bus", "car", "flight_transfer") else "train"

    transport_data = _load_budget_file("transport_costs.json")["modes"]
    accomm_data = _load_budget_file("accommodation_costs.json")["tiers"]
    food_data = _load_budget_file("food_costs.json")["tiers"]
    activity_data = _load_budget_file("activity_costs.json")["activities"]
    misc_data = _load_budget_file("miscellaneous_costs.json")["tiers"]

    core = _compute_core_costs(
        destinations,
        duration_days,
        travellers_count,
        mode,
        tier,
        distance_km,
        itinerary_items,
        transport_data,
        accomm_data,
        food_data,
        activity_data,
        misc_data,
    )

    total_est = core["total_estimated_inr"]
    has_budget_cap = available_budget_inr > 0
    is_within_budget = (not has_budget_cap) or (total_est <= available_budget_inr)
    remaining_budget_inr = round(available_budget_inr - total_est, 2) if has_budget_cap else 0.0
    shortfall_inr = round(max(0.0, total_est - available_budget_inr), 2) if has_budget_cap else 0.0

    # Identify top cost drivers & build affordable alternatives
    category_pairs = [
        ("Transportation (Intercity + Local)", core["transportation_inr"]),
        ("Accommodation", core["accommodation_inr"]),
        ("Food & Dining", core["food_inr"]),
        ("Activities & Guides", core["activities_inr"]),
        ("Miscellaneous", core["miscellaneous_inr"]),
    ]
    category_pairs.sort(key=lambda x: x[1], reverse=True)
    top_drivers = [f"{name} (₹{amt:,.0f})" for name, amt in category_pairs[:2] if amt > 0]

    insufficiency_reason = ""
    if not is_within_budget:
        insufficiency_reason = (
            f"Estimated total (₹{total_est:,.0f}) exceeds your available budget (₹{available_budget_inr:,.0f}) "
            f"by ₹{shortfall_inr:,.0f} for {travellers_count} traveller(s) over {duration_days} day(s). "
            f"Primary cost drivers: {', '.join(top_drivers)}."
        )

    alternatives: list[dict] = []
    # Alternative 1: Economical tier + Train/MSRTC Bus
    if tier != "budget" or mode in ("car", "flight_transfer"):
        econ_mode = "train" if mode != "bus" else "bus"
        econ = _compute_core_costs(
            destinations,
            duration_days,
            travellers_count,
            econ_mode,
            "budget",
            distance_km,
            itinerary_items,
            transport_data,
            accomm_data,
            food_data,
            activity_data,
            misc_data,
        )
        savings = round(total_est - econ["total_estimated_inr"], 2)
        if savings > 0:
            alternatives.append(
                {
                    "title": f"Switch to Economical Tier + {econ_mode.title()}",
                    "estimated_total_inr": econ["total_estimated_inr"],
                    "per_person_inr": econ["per_person_inr"],
                    "savings_inr": savings,
                    "fits_budget": (not has_budget_cap) or (econ["total_estimated_inr"] <= available_budget_inr),
                    "description": "Use sleeper/general train or MSRTC buses, budget lodges/MTDC dorms, and local eateries.",
                }
            )

    # Alternative 2: Shorter itinerary (1 fewer day)
    if duration_days > 2:
        shorter_days = duration_days - 1
        shorter = _compute_core_costs(
            destinations,
            shorter_days,
            travellers_count,
            "train" if mode == "flight_transfer" else mode,
            "budget" if not is_within_budget else tier,
            distance_km,
            itinerary_items,
            transport_data,
            accomm_data,
            food_data,
            activity_data,
            misc_data,
        )
        savings = round(total_est - shorter["total_estimated_inr"], 2)
        if savings > 0:
            alternatives.append(
                {
                    "title": f"Shorten Trip to {shorter_days} Days",
                    "estimated_total_inr": shorter["total_estimated_inr"],
                    "per_person_inr": shorter["per_person_inr"],
                    "savings_inr": savings,
                    "fits_budget": (not has_budget_cap) or (shorter["total_estimated_inr"] <= available_budget_inr),
                    "description": f"Reduces accommodation to {max(0, shorter_days - 1)} night(s) and trims daily food/local travel.",
                }
            )

    # Alternative 3: Focus on single primary destination to cut inter-destination travel
    if len(destinations) > 1:
        single_dest = [destinations[0]]
        reduced_dist = round(max(120.0, distance_km * 0.65), 1)
        single = _compute_core_costs(
            single_dest,
            duration_days,
            travellers_count,
            "train" if mode in ("car", "flight_transfer") else mode,
            "budget" if not is_within_budget else tier,
            reduced_dist,
            None,
            transport_data,
            accomm_data,
            food_data,
            activity_data,
            misc_data,
        )
        savings = round(total_est - single["total_estimated_inr"], 2)
        if savings > 0:
            alternatives.append(
                {
                    "title": f"Focus on {destinations[0].name} Only",
                    "estimated_total_inr": single["total_estimated_inr"],
                    "per_person_inr": single["per_person_inr"],
                    "savings_inr": savings,
                    "fits_budget": (not has_budget_cap) or (single["total_estimated_inr"] <= available_budget_inr),
                    "description": "Eliminates multi-city highway/inter-destination transit and saves ~35% travel distance.",
                }
            )

    # Practical recommendations
    recommendations = [
        f"Recommended Transport ({mode.replace('_', ' ').title()} / {tier.title()}): Estimated ₹{core['intercity_transport_inr']:,.0f} intercity + ₹{core['local_transport_inr']:,.0f} local auto/shuttle/bus.",
        f"Accommodation ({accomm_data[tier]['notes']}): ~₹{accomm_data[tier]['typical_inr']:,.0f}/night × {core['nights']} night(s) × {core['rooms_needed']} room(s).",
        f"Food ({food_data[tier]['notes']}): ~₹{food_data[tier]['daily_inr']:,.0f}/person/day.",
    ]
    if not is_within_budget or tier == "budget":
        recommendations.extend(
            [
                "Book MSRTC Shivshahi/ordinary buses or Indian Railways Second Sitting/Sleeper in advance for lowest fares.",
                "Stay at MTDC resorts, dharamshalas, or verified homestays near railheads to cut local cab costs.",
                "Avoid unnecessary hopping between distant regions (e.g., Konkan + Vidarbha) in a single short trip.",
            ]
        )

    verified_sites = core["verified_sites"]
    unverified_sites = core["unverified_sites"]

    return {
        "transportation_inr": core["transportation_inr"],
        "accommodation_inr": core["accommodation_inr"],
        "food_inr": core["food_inr"],
        "entry_fees_inr": core["entry_fees_inr"],
        "activities_inr": core["activities_inr"],
        "miscellaneous_inr": core["miscellaneous_inr"],
        "total_estimated_inr": total_est,
        "per_person_inr": core["per_person_inr"],
        "remaining_budget_inr": remaining_budget_inr,
        "breakdown_metadata": {
            "preference_tier": tier,
            "travel_mode": mode,
            "distance_km": distance_km,
            "distance_source": distance_source,
            "nights": core["nights"],
            "rooms_estimated": core["rooms_needed"],
            "transport_detail": {
                "intercity_transport_inr": core["intercity_transport_inr"],
                "local_transport_inr": core["local_transport_inr"],
            },
            "pocket_friendly_analysis": {
                "available_budget_inr": available_budget_inr,
                "is_within_budget": is_within_budget,
                "shortfall_inr": shortfall_inr,
                "insufficiency_reason": insufficiency_reason,
                "affordable_alternatives": alternatives,
                "recommendations": recommendations,
            },
            "entry_fee_verification": {
                "verified_sites": verified_sites,
                "unverified_sites": unverified_sites,
                "warning": (
                    f"{len(unverified_sites)} destination(s) have unavailable/unverified entry fees and are NOT treated as free (₹0). Check official portals."
                    if unverified_sites
                    else "All destination entry fees are verified."
                ),
            },
            "estimation_status": {
                "transportation": "estimated",
                "accommodation": "estimated",
                "food": "estimated",
                "entry_fees": "verified_partial" if unverified_sites and verified_sites else ("verified" if verified_sites else "unavailable"),
                "activities": "estimated",
                "miscellaneous": "estimated",
            },
        },
    }
