"""Travel Report Generator API routes."""

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.core.dependencies import ensure_trip_access, get_current_user
from app.database import get_db
from app.models import Trip, User
from app.services.pdf_generator import generate_trip_pdf

router = APIRouter(prefix="/api/reports", tags=["Reports"])


@router.get("/trip/{trip_id}/pdf")
def download_trip_report_pdf(trip_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    trip = db.get(Trip, trip_id)
    if not trip:
        raise HTTPException(status_code=404, detail=f"Trip '{trip_id}' not found.")
    ensure_trip_access(trip, current_user)
    pdf_path = generate_trip_pdf(db, trip)
    return FileResponse(
        path=str(pdf_path),
        media_type="application/pdf",
        filename=f"MahaYatra_{trip.title.replace(' ', '_')}.pdf",
    )
