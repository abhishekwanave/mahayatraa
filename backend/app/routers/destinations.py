"""Destinations, Categories, Explore the Place, and Best Time to Visit API routes."""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Destination, DestinationCategory, OfficialSource
from app.schemas.destination import (
    CategoryOut,
    DestinationDetailOut,
    DestinationSummaryOut,
    ImageOut,
    OfficialSourceOut,
)

router = APIRouter(prefix="/api/destinations", tags=["Destinations"])


def _to_summary(d: Destination, cat_map: dict[str, str]) -> DestinationSummaryOut:
    primary_img = ImageOut.model_validate(d.images[0]) if d.images else None
    return DestinationSummaryOut(
        id=d.id,
        name=d.name,
        category_id=d.category_id,
        category_name=cat_map.get(d.category_id, d.category_id),
        district=d.district,
        region=d.region,
        nearest_hub=d.nearest_hub,
        approx_hub_distance_km=d.approx_hub_distance_km,
        tagline=d.tagline,
        peak_season=d.peak_season,
        best_months=d.best_months_json or [],
        entry_fee=d.entry_fee_json or {},
        tags=d.tags_json or [],
        primary_image=primary_img,
    )


@router.get("/categories", response_model=list[CategoryOut])
def list_categories(db: Session = Depends(get_db)):
    return db.query(DestinationCategory).order_by(DestinationCategory.name).all()


@router.get("/filters")
def list_filter_options(db: Session = Depends(get_db)):
    dests = db.query(Destination).all()
    regions = sorted({d.region for d in dests})
    districts = sorted({d.district for d in dests})
    return {"regions": regions, "districts": districts}


@router.get("", response_model=list[DestinationSummaryOut])
def list_destinations(
    q: str = Query(default="", description="Search by name, district, tagline, or tag"),
    category_id: str = Query(default="", description="Filter by category ID"),
    region: str = Query(default="", description="Filter by Maharashtra region"),
    district: str = Query(default="", description="Filter by district"),
    month: int | None = Query(default=None, ge=1, le=12, description="Filter by recommended visit month (1-12)"),
    db: Session = Depends(get_db),
):
    cats = db.query(DestinationCategory).all()
    cat_map = {c.id: c.name for c in cats}

    query = db.query(Destination)
    if category_id:
        query = query.filter(Destination.category_id == category_id)
    if region:
        query = query.filter(Destination.region == region)
    if district:
        query = query.filter(Destination.district == district)

    dests = query.order_by(Destination.name).all()

    results = []
    q_lower = q.strip().lower()
    for d in dests:
        if month is not None and month not in (d.best_months_json or []):
            continue
        if q_lower:
            haystack = " ".join(
                [
                    d.name,
                    d.district,
                    d.region,
                    d.tagline,
                    " ".join(d.tags_json or []),
                ]
            ).lower()
            if q_lower not in haystack:
                continue
        results.append(_to_summary(d, cat_map))
    return results


@router.get("/{destination_id}", response_model=DestinationDetailOut)
def get_destination_detail(destination_id: str, db: Session = Depends(get_db)):
    d = db.get(Destination, destination_id)
    if not d:
        raise HTTPException(status_code=404, detail=f"Destination '{destination_id}' not found.")

    cats = db.query(DestinationCategory).all()
    cat_map = {c.id: c.name for c in cats}
    summary = _to_summary(d, cat_map)

    source_ids = d.source_ids_json or []
    sources = (
        db.query(OfficialSource).filter(OfficialSource.id.in_(source_ids)).all()
        if source_ids
        else []
    )

    return DestinationDetailOut(
        **summary.model_dump(),
        overview=d.overview,
        history_summary=d.history_summary,
        cultural_significance=d.cultural_significance,
        facilities=d.facilities_json or [],
        local_info=d.local_info_json or {},
        travel_tips=d.travel_tips_json or [],
        restrictions=d.restrictions_json or [],
        seasonal_guidance=d.seasonal_guidance_json or {},
        festivals=d.festivals_json or [],
        attractions=d.attractions,
        images=d.images,
        official_sources=[OfficialSourceOut.model_validate(s) for s in sources],
    )
