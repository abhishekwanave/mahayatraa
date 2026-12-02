"""Destination Gallery, Destination-Specific SVG Illustrations & Fallback API routes."""

import html
import hashlib
from pathlib import Path
from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import FileResponse, Response
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.models import Destination, DestinationCategory, DestinationImage

PHOTOS_DIR = settings.BASE_DIR / "static" / "destination_photos"

router = APIRouter(prefix="/api/gallery", tags=["Gallery"])

CATEGORY_PALETTE = {
    "cat-caves": ("#4338CA", "#312E81", "#E0E7FF", "Rock-Cut Caves"),
    "cat-forts": ("#9A3412", "#7C2D12", "#FFEDD5", "Historic Fort"),
    "cat-hill-stations": ("#15803D", "#14532D", "#DCFCE7", "Hill Station"),
    "cat-beaches": ("#0369A1", "#0C4A6E", "#E0F2FE", "Konkan Beach"),
    "cat-religious-places": ("#B45309", "#78350F", "#FEF3C7", "Sacred Heritage"),
    "cat-wildlife-nature": ("#166534", "#064E3B", "#D1FAE5", "Wildlife & Nature"),
    "cat-waterfalls": ("#0E7490", "#164E63", "#CFFAFE", "Waterfall"),
    "cat-historical-places": ("#9F1239", "#881337", "#FFE4E6", "Historical Monument"),
    "cat-cities-heritage": ("#1E3A8A", "#1E293B", "#DBEAFE", "Heritage City"),
}


def _category_motif(category_id: str, primary: str, dark: str) -> str:
    if category_id == "cat-forts":
        return (
            f'<path d="M0 370 L180 250 L290 250 L290 215 L320 215 L320 230 L350 230 L350 215 L380 215 '
            f'L380 230 L410 230 L410 215 L440 215 L440 250 L620 280 L800 220 L800 450 L0 450 Z" fill="{dark}" opacity="0.28"/>'
            f'<path d="M260 250 L500 250 L500 390 L260 390 Z" fill="{primary}" opacity="0.22"/>'
        )
    if category_id == "cat-caves":
        return (
            f'<path d="M0 450 L0 160 Q400 70 800 160 L800 450 Z" fill="{dark}" opacity="0.22"/>'
            f'<path d="M230 450 L230 270 A170 150 0 0 1 570 270 L570 450 Z" fill="{primary}" opacity="0.35"/>'
            f'<path d="M315 450 L315 310 A85 75 0 0 1 485 310 L485 450 Z" fill="{dark}" opacity="0.45"/>'
        )
    if category_id == "cat-beaches":
        return (
            f'<path d="M0 310 Q200 285 400 310 T800 310 L800 450 L0 450 Z" fill="{primary}" opacity="0.28"/>'
            f'<path d="M0 355 Q200 335 400 355 T800 355 L800 450 L0 450 Z" fill="{dark}" opacity="0.30"/>'
            f'<circle cx="650" cy="120" r="46" fill="#F59E0B" opacity="0.45"/>'
        )
    if category_id == "cat-waterfalls":
        return (
            f'<path d="M0 450 L0 180 L280 210 L280 450 Z" fill="{dark}" opacity="0.26"/>'
            f'<path d="M520 450 L520 200 L800 170 L800 450 Z" fill="{dark}" opacity="0.26"/>'
            f'<rect x="330" y="195" width="140" height="255" fill="{primary}" opacity="0.28"/>'
            f'<path d="M355 200 L355 430 M400 200 L400 440 M445 200 L445 430" stroke="#FFFFFF" stroke-width="5" opacity="0.6"/>'
        )
    if category_id == "cat-religious-places":
        return (
            f'<path d="M320 450 L320 280 L400 150 L480 280 L480 450 Z" fill="{primary}" opacity="0.28"/>'
            f'<path d="M0 370 L800 370 L800 450 L0 450 Z" fill="{dark}" opacity="0.24"/>'
            f'<circle cx="400" cy="140" r="10" fill="{dark}" opacity="0.55"/>'
        )
    if category_id == "cat-wildlife-nature":
        return (
            f'<path d="M0 350 Q250 290 500 340 T800 320 L800 450 L0 450 Z" fill="{dark}" opacity="0.26"/>'
            f'<polygon points="150,350 190,220 230,350" fill="{primary}" opacity="0.32"/>'
            f'<polygon points="610,340 660,190 710,340" fill="{primary}" opacity="0.32"/>'
        )
    return (
        f'<path d="M0 360 L180 220 L340 310 L520 180 L700 290 L800 230 L800 450 L0 450 Z" fill="{primary}" opacity="0.20"/>'
        f'<path d="M0 395 L220 275 L420 355 L620 245 L800 325 L800 450 L0 450 Z" fill="{dark}" opacity="0.28"/>'
    )


@router.get("")
def list_gallery(
    category_id: str = Query(default=""),
    verified_only: bool = Query(default=False),
    db: Session = Depends(get_db),
):
    cats = {c.id: c.name for c in db.query(DestinationCategory).all()}
    q = db.query(DestinationImage).join(Destination)
    if category_id:
        q = q.filter(Destination.category_id == category_id)
    if verified_only:
        q = q.filter(DestinationImage.is_fallback == 0)

    items = []
    for img in q.order_by(Destination.name).all():
        d = img.destination
        items.append(
            {
                "id": img.id,
                "destination_id": d.id,
                "destination_name": d.name,
                "district": d.district,
                "category_id": d.category_id,
                "category_name": cats.get(d.category_id, d.category_id),
                "title": img.title,
                "image_url": img.image_url,
                "source_url": img.source_url,
                "attribution": img.attribution,
                "license": img.license,
                "is_fallback": bool(img.is_fallback),
            }
        )
    return {"items": items, "total": len(items)}


@router.get("/photo/{destination_id}")
def get_destination_photo(destination_id: str, db: Session = Depends(get_db)):
    """Serve verified cached destination photograph, or gracefully fall back to destination SVG."""
    for ext, media_type in ((".jpg", "image/jpeg"), (".png", "image/png"), (".webp", "image/webp")):
        candidate = PHOTOS_DIR / f"{destination_id}{ext}"
        if candidate.exists() and candidate.stat().st_size > 2000:
            return FileResponse(path=str(candidate), media_type=media_type, headers={"Cache-Control": "public, max-age=86400"})
    return get_destination_svg(destination_id, db=db)


@router.get("/destination/{destination_id}.svg")
def get_destination_svg(destination_id: str, db: Session = Depends(get_db)):
    d = db.get(Destination, destination_id)
    if not d:
        raise HTTPException(status_code=404, detail="Destination not found")
    primary, dark, bg, cat_label = CATEGORY_PALETTE.get(
        d.category_id, ("#9A3412", "#7C2D12", "#FFF7ED", "Maharashtra Destination")
    )
    # Deterministic sun/accent offset per destination so every card is visually distinct
    digest = int(hashlib.md5(d.id.encode("utf-8")).hexdigest()[:4], 16)
    sun_x = 120 + (digest % 560)
    sun_y = 85 + ((digest >> 4) % 55)
    motif = _category_motif(d.category_id, primary, dark)
    safe_name = html.escape(d.name)
    safe_sub = html.escape(f"{d.district} • {d.region} • {cat_label}")
    safe_season = html.escape(f"Peak Season: {d.peak_season}")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{bg}"/>
      <stop offset="100%" stop-color="#FFFFFF"/>
    </linearGradient>
  </defs>
  <rect width="800" height="450" fill="url(#sky)"/>
  <circle cx="{sun_x}" cy="{sun_y}" r="42" fill="{primary}" opacity="0.16"/>
  {motif}
  <rect x="40" y="138" width="720" height="145" rx="18" fill="#FFFFFF" fill-opacity="0.88"/>
  <text x="400" y="196" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="30" font-weight="700" fill="{dark}">{safe_name}</text>
  <text x="400" y="232" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="600" fill="{primary}">{safe_sub}</text>
  <text x="400" y="260" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="13" fill="#475569">{safe_season}</text>
</svg>"""
    return Response(content=svg, media_type="image/svg+xml", headers={"Cache-Control": "public, max-age=86400"})


@router.get("/fallback/{category_id}.svg")
def get_category_fallback_svg(category_id: str):
    primary, dark, bg, label = CATEGORY_PALETTE.get(
        category_id, ("#9A3412", "#7C2D12", "#FFF7ED", "Maharashtra Destination")
    )
    motif = _category_motif(category_id, primary, dark)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{bg}"/>
      <stop offset="100%" stop-color="#FFFFFF"/>
    </linearGradient>
  </defs>
  <rect width="800" height="450" fill="url(#g)"/>
  {motif}
  <text x="400" y="210" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="28" font-weight="700" fill="{dark}">{html.escape(label)}</text>
  <text x="400" y="246" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="15" fill="#475569">MahaYatra Local Vector Illustration</text>
</svg>"""
    return Response(content=svg, media_type="image/svg+xml", headers={"Cache-Control": "public, max-age=86400"})
