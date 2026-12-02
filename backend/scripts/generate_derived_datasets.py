"""Generate derived dataset JSON files from destinations.json."""

import json
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def main() -> None:
    with open(DATA_DIR / "destinations" / "destinations.json", "r", encoding="utf-8") as f:
        dests = json.load(f)

    # 1. destination_tags.json
    all_tags: dict[str, dict] = {}
    for d in dests:
        for t in d.get("tags", []):
            if t not in all_tags:
                all_tags[t] = {"tag": t, "destination_ids": []}
            all_tags[t]["destination_ids"].append(d["id"])
    with open(DATA_DIR / "destinations" / "destination_tags.json", "w", encoding="utf-8") as f:
        json.dump(list(all_tags.values()), f, ensure_ascii=False, indent=2)
    print(f"destination_tags.json: {len(all_tags)} unique tags")

    # 2. destination_images.json
    images = []
    for d in dests:
        img = d.get("verified_image")
        if img:
            images.append({"destination_id": d["id"], "destination_name": d["name"], **img})
    with open(DATA_DIR / "destinations" / "destination_images.json", "w", encoding="utf-8") as f:
        json.dump(images, f, ensure_ascii=False, indent=2)
    print(f"destination_images.json: {len(images)} images ({len(dests) - len(images)} using fallback)")

    # 3. destination_facilities.json
    facilities = [
        {"destination_id": d["id"], "destination_name": d["name"], "facilities": d.get("facilities", [])}
        for d in dests
    ]
    with open(DATA_DIR / "destinations" / "destination_facilities.json", "w", encoding="utf-8") as f:
        json.dump(facilities, f, ensure_ascii=False, indent=2)

    # 4. destination_sources.json
    dsources = [
        {"destination_id": d["id"], "source_ids": d.get("source_ids", [])}
        for d in dests
    ]
    with open(DATA_DIR / "sources" / "destination_sources.json", "w", encoding="utf-8") as f:
        json.dump(dsources, f, ensure_ascii=False, indent=2)

    # 5. Travel guide split files
    tg_dir = DATA_DIR / "travel_guide"
    tg_dir.mkdir(parents=True, exist_ok=True)

    with open(tg_dir / "destination_history.json", "w", encoding="utf-8") as f:
        json.dump(
            [
                {
                    "destination_id": d["id"],
                    "name": d["name"],
                    "history_summary": d.get("history_summary", ""),
                    "cultural_significance": d.get("cultural_significance", ""),
                }
                for d in dests
            ],
            f,
            ensure_ascii=False,
            indent=2,
        )

    with open(tg_dir / "attractions.json", "w", encoding="utf-8") as f:
        json.dump(
            [{"destination_id": d["id"], "name": d["name"], "attractions": d.get("attractions", [])} for d in dests],
            f,
            ensure_ascii=False,
            indent=2,
        )

    with open(tg_dir / "travel_tips.json", "w", encoding="utf-8") as f:
        json.dump(
            [
                {
                    "destination_id": d["id"],
                    "name": d["name"],
                    "travel_tips": d.get("travel_tips", []),
                    "restrictions": d.get("restrictions", []),
                }
                for d in dests
            ],
            f,
            ensure_ascii=False,
            indent=2,
        )

    with open(tg_dir / "best_time_to_visit.json", "w", encoding="utf-8") as f:
        json.dump(
            [
                {
                    "destination_id": d["id"],
                    "name": d["name"],
                    "best_months": d.get("best_months", []),
                    "peak_season": d.get("peak_season", ""),
                    "seasonal_guidance": d.get("seasonal_guidance", {}),
                }
                for d in dests
            ],
            f,
            ensure_ascii=False,
            indent=2,
        )

    with open(tg_dir / "seasonal_information.json", "w", encoding="utf-8") as f:
        json.dump(
            [
                {
                    "destination_id": d["id"],
                    "name": d["name"],
                    "seasonal_guidance": d.get("seasonal_guidance", {}),
                    "festivals": d.get("festivals", []),
                }
                for d in dests
            ],
            f,
            ensure_ascii=False,
            indent=2,
        )

    with open(tg_dir / "local_information.json", "w", encoding="utf-8") as f:
        json.dump(
            [{"destination_id": d["id"], "name": d["name"], "local_info": d.get("local_info", {})} for d in dests],
            f,
            ensure_ascii=False,
            indent=2,
        )

    with open(tg_dir / "destination_restrictions.json", "w", encoding="utf-8") as f:
        json.dump(
            [{"destination_id": d["id"], "name": d["name"], "restrictions": d.get("restrictions", [])} for d in dests],
            f,
            ensure_ascii=False,
            indent=2,
        )

    # 6. Budget files
    budget_dir = DATA_DIR / "budget"
    with open(budget_dir / "entry_fees.json", "w", encoding="utf-8") as f:
        json.dump(
            [{"destination_id": d["id"], "name": d["name"], "entry_fee": d.get("entry_fee", {})} for d in dests],
            f,
            ensure_ascii=False,
            indent=2,
        )

    transport = {
        "description": "Reference transport cost estimates per km by mode and tier",
        "modes": {
            "train": {
                "budget_per_km_inr": 0.5,
                "standard_per_km_inr": 1.2,
                "premium_per_km_inr": 2.5,
                "notes": "General/Sleeper, AC 3-Tier, AC 2-Tier respectively",
            },
            "bus": {
                "budget_per_km_inr": 0.8,
                "standard_per_km_inr": 1.5,
                "premium_per_km_inr": 3.0,
                "notes": "MSRTC ordinary, semi-luxury, Shivneri/Volvo",
            },
            "car": {
                "budget_per_km_inr": 5.0,
                "standard_per_km_inr": 8.0,
                "premium_per_km_inr": 14.0,
                "notes": "Hatchback, sedan, SUV/Innova; includes fuel estimate",
            },
            "flight_transfer": {
                "budget_per_trip_inr": 3000,
                "standard_per_trip_inr": 5500,
                "premium_per_trip_inr": 10000,
                "notes": "Domestic economy; varies by route and booking time",
            },
        },
        "verification_status": "estimated",
        "notes": "Approximate reference rates. Actual fares depend on route, booking time, and vehicle type.",
    }
    with open(budget_dir / "transport_costs.json", "w", encoding="utf-8") as f:
        json.dump(transport, f, ensure_ascii=False, indent=2)

    accommodation = {
        "description": "Reference accommodation cost per night by tier",
        "tiers": {
            "budget": {"min_inr": 500, "max_inr": 1500, "typical_inr": 800, "notes": "Dormitories, lodges, basic guesthouses"},
            "standard": {"min_inr": 1500, "max_inr": 4000, "typical_inr": 2500, "notes": "Mid-range hotels, MTDC resorts"},
            "premium": {"min_inr": 4000, "max_inr": 15000, "typical_inr": 7000, "notes": "Premium hotels, heritage properties"},
        },
        "verification_status": "estimated",
        "notes": "Rates vary by location, season, and availability.",
    }
    with open(budget_dir / "accommodation_costs.json", "w", encoding="utf-8") as f:
        json.dump(accommodation, f, ensure_ascii=False, indent=2)

    food = {
        "description": "Reference daily food cost per person by tier",
        "tiers": {
            "budget": {"daily_inr": 300, "notes": "Street food, local dhabas, basic meals"},
            "standard": {"daily_inr": 700, "notes": "Restaurant meals, mix of casual and sit-down"},
            "premium": {"daily_inr": 1500, "notes": "Fine dining, hotel restaurants, specialty cuisine"},
        },
        "verification_status": "estimated",
    }
    with open(budget_dir / "food_costs.json", "w", encoding="utf-8") as f:
        json.dump(food, f, ensure_ascii=False, indent=2)

    activity = {
        "description": "Reference activity costs by type",
        "activities": {
            "heritage_sightseeing": {"typical_inr": 0, "notes": "Entry fee handled separately"},
            "boat_ride": {"typical_inr": 200, "notes": "Per person; varies by duration and location"},
            "safari": {"typical_inr": 1500, "notes": "Per person for shared gypsy; private safaris cost more"},
            "trekking_guide": {"typical_inr": 500, "notes": "Per group; optional"},
            "water_sports": {"typical_inr": 800, "notes": "Per activity; varies by coastal operator"},
            "ropeway": {"typical_inr": 250, "notes": "Round trip per person; varies by site"},
        },
        "verification_status": "estimated",
    }
    with open(budget_dir / "activity_costs.json", "w", encoding="utf-8") as f:
        json.dump(activity, f, ensure_ascii=False, indent=2)

    misc = {
        "description": "Reference daily miscellaneous costs per person",
        "tiers": {
            "budget": {"daily_inr": 150, "notes": "Water, snacks, tips"},
            "standard": {"daily_inr": 350, "notes": "Water, snacks, tips, souvenirs"},
            "premium": {"daily_inr": 700, "notes": "Shopping, souvenirs, premium services"},
        },
        "verification_status": "estimated",
    }
    with open(budget_dir / "miscellaneous_costs.json", "w", encoding="utf-8") as f:
        json.dump(misc, f, ensure_ascii=False, indent=2)

    # 7. Trip planner files
    durations = []
    for d in dests:
        for a in d.get("attractions", []):
            durations.append(
                {
                    "destination_id": d["id"],
                    "attraction_name": a["name"],
                    "activity_type": a.get("activity_type", "general"),
                    "recommended_hours": a.get("recommended_hours", 1.0),
                }
            )
    with open(DATA_DIR / "trip_planner" / "activity_durations.json", "w", encoding="utf-8") as f:
        json.dump(durations, f, ensure_ascii=False, indent=2)

    templates = [
        {"id": "tmpl-weekend", "name": "Weekend Getaway", "days": 2, "max_destinations": 1, "style": "relaxed"},
        {"id": "tmpl-short", "name": "Short Trip", "days": 3, "max_destinations": 2, "style": "moderate"},
        {"id": "tmpl-standard", "name": "Standard Tour", "days": 5, "max_destinations": 3, "style": "moderate"},
        {"id": "tmpl-extended", "name": "Extended Explorer", "days": 7, "max_destinations": 5, "style": "comprehensive"},
        {"id": "tmpl-grand", "name": "Grand Maharashtra Tour", "days": 10, "max_destinations": 7, "style": "comprehensive"},
    ]
    with open(DATA_DIR / "trip_planner" / "itinerary_templates.json", "w", encoding="utf-8") as f:
        json.dump(templates, f, ensure_ascii=False, indent=2)

    # 8. RAG knowledge documents
    rag_dir = DATA_DIR / "rag_knowledge"
    rag_dir.mkdir(parents=True, exist_ok=True)
    knowledge_docs = []
    for d in dests:
        parts = [
            f"{d['name']} ({d.get('district', '')}, {d.get('region', '')}).",
            d.get("tagline", ""),
            d.get("overview", ""),
            d.get("history_summary", ""),
            d.get("cultural_significance", ""),
        ]
        for a in d.get("attractions", []):
            parts.append(f"Attraction: {a['name']} - {a.get('description', '')}")
        for tip in d.get("travel_tips", []):
            parts.append(f"Tip: {tip}")
        for rest in d.get("restrictions", []):
            parts.append(f"Restriction: {rest}")
        parts.append(f"Peak season: {d.get('peak_season', '')}.")
        knowledge_docs.append(
            {
                "id": f"doc-{d['id']}",
                "destination_id": d["id"],
                "title": d["name"],
                "content": " ".join(p for p in parts if p),
                "category": d["category_id"],
                "tags": d.get("tags", []),
            }
        )
    with open(rag_dir / "knowledge_documents.json", "w", encoding="utf-8") as f:
        json.dump(knowledge_docs, f, ensure_ascii=False, indent=2)
    print(f"knowledge_documents.json: {len(knowledge_docs)} documents")
    print("All derived datasets generated successfully.")


if __name__ == "__main__":
    main()
