"""Travel Checklist API routes."""

import json
import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config import settings
from app.core.dependencies import ensure_trip_access, get_current_user
from app.database import get_db
from app.models import Trip, TripChecklistItem, User
from app.schemas.expense import ChecklistItemCreate, ChecklistItemOut, ChecklistItemUpdate
from app.services.checklist_service import attach_templates_to_trip

router = APIRouter(prefix="/api/checklists", tags=["Checklists"])


@router.get("/templates")
def list_checklist_templates():
    with open(settings.DATA_DIR / "checklists" / "checklist_templates.json", "r", encoding="utf-8") as f:
        templates = json.load(f)
    with open(settings.DATA_DIR / "checklists" / "checklist_categories.json", "r", encoding="utf-8") as f:
        cats = json.load(f)
    return {"templates": templates, "categories": cats}


@router.get("/trip/{trip_id}", response_model=list[ChecklistItemOut])
def get_trip_checklist(trip_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    trip = db.get(Trip, trip_id)
    if not trip:
        raise HTTPException(status_code=404, detail=f"Trip '{trip_id}' not found.")
    ensure_trip_access(trip, current_user)
    return (
        db.query(TripChecklistItem)
        .filter(TripChecklistItem.trip_id == trip_id)
        .order_by(TripChecklistItem.order_index.asc())
        .all()
    )


@router.post("/trip/{trip_id}/attach-template", response_model=list[ChecklistItemOut])
def attach_template(trip_id: str, template_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    trip = db.get(Trip, trip_id)
    if not trip:
        raise HTTPException(status_code=404, detail=f"Trip '{trip_id}' not found.")
    ensure_trip_access(trip, current_user)
    destinations = [td.destination for td in trip.destinations]
    attach_templates_to_trip(db, trip_id, destinations, template_ids=[template_id])
    db.commit()
    return (
        db.query(TripChecklistItem)
        .filter(TripChecklistItem.trip_id == trip_id)
        .order_by(TripChecklistItem.order_index.asc())
        .all()
    )


@router.post("/trip/{trip_id}/items", response_model=ChecklistItemOut, status_code=201)
def add_custom_checklist_item(trip_id: str, payload: ChecklistItemCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    trip = db.get(Trip, trip_id)
    if not trip:
        raise HTTPException(status_code=404, detail=f"Trip '{trip_id}' not found.")
    ensure_trip_access(trip, current_user)
    count = db.query(TripChecklistItem).filter(TripChecklistItem.trip_id == trip_id).count()
    item = TripChecklistItem(
        id=f"chkitem-{uuid.uuid4().hex[:10]}",
        trip_id=trip_id,
        category=payload.category.strip(),
        title=payload.title.strip(),
        is_completed=False,
        is_custom=True,
        template_id="custom",
        order_index=count + 1,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.patch("/items/{item_id}", response_model=ChecklistItemOut)
def update_checklist_item(item_id: str, payload: ChecklistItemUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    item = db.get(TripChecklistItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Checklist item not found.")
    trip = db.get(Trip, item.trip_id)
    if trip:
        ensure_trip_access(trip, current_user)
    if payload.is_completed is not None:
        item.is_completed = payload.is_completed
    if payload.title is not None:
        item.title = payload.title.strip()
    if payload.category is not None:
        item.category = payload.category.strip()
    db.commit()
    db.refresh(item)
    return item


@router.delete("/items/{item_id}")
def delete_checklist_item(item_id: str, db: Session = Depends(get_db)):
    item = db.get(TripChecklistItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Checklist item not found.")
    db.delete(item)
    db.commit()
    return {"deleted": True, "item_id": item_id}
