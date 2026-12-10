"""Idempotent database seeding from validated JSON datasets."""

import json
from sqlalchemy import inspect, text
from sqlalchemy.orm import Session

from app.config import settings
from app.database import Base, engine
from app.models import (
    Destination,
    DestinationAttraction,
    DestinationCategory,
    DestinationImage,
    OfficialSource,
)
from app.services.auth_service import seed_demo_accounts


def _ensure_additive_columns() -> None:
    """Safely add additive columns to existing tables without dropping data."""
    inspector = inspect(engine)
    if inspector.has_table("trips"):
        cols = {c["name"] for c in inspector.get_columns("trips")}
        if "owner_user_id" not in cols:
            with engine.begin() as conn:
                conn.execute(text("ALTER TABLE trips ADD COLUMN owner_user_id VARCHAR"))


def _load_json(relative_path: str):
    path = settings.DATA_DIR / relative_path
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def seed_reference_data(db: Session, force: bool = False) -> dict[str, int]:
    """Upsert reference tables (categories, sources, 75 destinations, attractions, images)
    and seed 4 demo user accounts. Preserves all user-created trips, expenses, checklists, and settlements.
    """
    _ensure_additive_columns()
    Base.metadata.create_all(bind=engine)
    seed_demo_accounts(db)
    if not force:
        dest_count = db.query(Destination).count()
        cat_count = db.query(DestinationCategory).count()
        src_count = db.query(OfficialSource).count()
        if dest_count == 75 and cat_count >= 9 and src_count >= 14:
            return {"categories": cat_count, "sources": src_count, "destinations": dest_count}

    # 1. Categories
    categories_raw = _load_json("destinations/destination_categories.json")
    categories = categories_raw if isinstance(categories_raw, list) else categories_raw.get("categories", [])
    for cat in categories:
        existing = db.get(DestinationCategory, cat["id"])
        if existing:
            existing.slug = cat["slug"]
            existing.name = cat["name"]
            existing.description = cat["description"]
        else:
            db.add(
                DestinationCategory(
                    id=cat["id"],
                    slug=cat["slug"],
                    name=cat["name"],
                    description=cat["description"],
                )
            )
    db.flush()

    # 2. Official Sources
    sources_raw = _load_json("sources/source_registry.json")
    sources = sources_raw if isinstance(sources_raw, list) else sources_raw.get("sources", [])
    for src in sources:
        existing = db.get(OfficialSource, src["id"])
        if existing:
            existing.organisation_name = src["organisation_name"]
            existing.website_title = src["website_title"]
            existing.description = src["description"]
            existing.url = src["url"]
            existing.source_type = src["source_type"]
            existing.verification_status = src["verification_status"]
            existing.last_checked = src.get("last_checked", "2026-11-29")
        else:
            db.add(
                OfficialSource(
                    id=src["id"],
                    organisation_name=src["organisation_name"],
                    website_title=src["website_title"],
                    description=src["description"],
                    url=src["url"],
                    source_type=src["source_type"],
                    verification_status=src["verification_status"],
                    last_checked=src.get("last_checked", "2026-11-29"),
                )
            )
    db.flush()

    # 3. Destinations (exactly 75)
    destinations = _load_json("destinations/destinations.json")
    manifest_path = settings.DATA_DIR / "destinations" / "destination_images_manifest.json"
    image_manifest = {}
    if manifest_path.exists():
        with open(manifest_path, "r", encoding="utf-8") as mf:
            image_manifest = {item["destination_id"]: item for item in json.load(mf)}
    for d in destinations:
        existing = db.get(Destination, d["id"])
        if existing:
            existing.name = d["name"]
            existing.category_id = d["category_id"]
            existing.district = d["district"]
            existing.region = d["region"]
            existing.nearest_hub = d["nearest_hub"]
            existing.approx_hub_distance_km = float(d.get("approx_hub_distance_km", 0))
            existing.tagline = d["tagline"]
            existing.overview = d["overview"]
            existing.history_summary = d["history_summary"]
            existing.cultural_significance = d["cultural_significance"]
            existing.facilities_json = d.get("facilities", [])
            existing.local_info_json = d.get("local_info", {})
            existing.travel_tips_json = d.get("travel_tips", [])
            existing.restrictions_json = d.get("restrictions", [])
            existing.best_months_json = d.get("best_months", [])
            existing.peak_season = d.get("peak_season", "")
            existing.seasonal_guidance_json = d.get("seasonal_guidance", {})
            existing.festivals_json = d.get("festivals", [])
            existing.entry_fee_json = d.get("entry_fee", {})
            existing.source_ids_json = d.get("source_ids", [])
            existing.tags_json = d.get("tags", [])
            # Refresh child attractions & images cleanly
            existing.attractions.clear()
            existing.images.clear()
            dest_obj = existing
        else:
            dest_obj = Destination(
                id=d["id"],
                name=d["name"],
                category_id=d["category_id"],
                district=d["district"],
                region=d["region"],
                nearest_hub=d["nearest_hub"],
                approx_hub_distance_km=float(d.get("approx_hub_distance_km", 0)),
                tagline=d["tagline"],
                overview=d["overview"],
                history_summary=d["history_summary"],
                cultural_significance=d["cultural_significance"],
                facilities_json=d.get("facilities", []),
                local_info_json=d.get("local_info", {}),
                travel_tips_json=d.get("travel_tips", []),
                restrictions_json=d.get("restrictions", []),
                best_months_json=d.get("best_months", []),
                peak_season=d.get("peak_season", ""),
                seasonal_guidance_json=d.get("seasonal_guidance", {}),
                festivals_json=d.get("festivals", []),
                entry_fee_json=d.get("entry_fee", {}),
                source_ids_json=d.get("source_ids", []),
                tags_json=d.get("tags", []),
            )
            db.add(dest_obj)

        for attr in d.get("attractions", []):
            dest_obj.attractions.append(
                DestinationAttraction(
                    name=attr["name"],
                    activity_type=attr.get("activity_type", "heritage_sightseeing"),
                    recommended_hours=float(attr.get("recommended_hours", 1.0)),
                    description=attr.get("description", ""),
                )
            )

        m_img = image_manifest.get(d["id"])
        if m_img:
            dest_obj.images.append(
                DestinationImage(
                    title=m_img["title"],
                    image_url=m_img["image_url"],
                    source_url=m_img["source_url"],
                    attribution=m_img["attribution"],
                    license=m_img["license"],
                    category_id=m_img.get("category_id", d["category_id"]),
                    is_fallback=1 if m_img.get("is_fallback") else 0,
                )
            )
        else:
            dest_obj.images.append(
                DestinationImage(
                    title=f"{d['name']} — {d['district']} ({d['region']})",
                    image_url=f"/api/gallery/destination/{d['id']}.svg",
                    source_url=f"/explore/{d['id']}",
                    attribution="MahaYatra Local Vector Fallback",
                    license="Project Fallback Asset",
                    category_id="imgcat-fallback",
                    is_fallback=1,
                )
            )

    db.commit()
    return {
        "categories": len(categories),
        "sources": len(sources),
        "destinations": len(destinations),
    }
