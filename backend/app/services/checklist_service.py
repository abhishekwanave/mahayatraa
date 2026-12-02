"""Travel Checklist service — attaches predefined templates based on destination categories and manages custom items."""

import json
import uuid
from sqlalchemy.orm import Session

from app.config import settings
from app.models import Destination, TripChecklistItem


def _load_checklist_data() -> tuple[list[dict], list[dict], dict[str, str]]:
    with open(settings.DATA_DIR / "checklists" / "checklist_templates.json", "r", encoding="utf-8") as f:
        templates = json.load(f)
    with open(settings.DATA_DIR / "checklists" / "checklist_items.json", "r", encoding="utf-8") as f:
        items = json.load(f)
    with open(settings.DATA_DIR / "checklists" / "checklist_categories.json", "r", encoding="utf-8") as f:
        cats_raw = json.load(f)
    cats = cats_raw if isinstance(cats_raw, list) else cats_raw.get("categories", [])
    cat_map = {c["id"]: c["name"] for c in cats}
    return templates, items, cat_map


def attach_templates_to_trip(db: Session, trip_id: str, destinations: list[Destination], template_ids: list[str] | None = None) -> list[TripChecklistItem]:
    """Attach matching predefined checklist items to a trip if not already attached."""
    templates, items, cat_map = _load_checklist_data()

    if template_ids is None:
        dest_cats = {d.category_id for d in destinations}
        selected_templates = set()
        for tpl in templates:
            app_cats = tpl.get("applicable_categories", [])
            if "all" in app_cats or any(c in dest_cats for c in app_cats):
                selected_templates.add(tpl["id"])
    else:
        selected_templates = set(template_ids)

    existing_titles = {
        row.title
        for row in db.query(TripChecklistItem).filter(TripChecklistItem.trip_id == trip_id).all()
    }
    current_max_order = db.query(TripChecklistItem).filter(TripChecklistItem.trip_id == trip_id).count()

    created: list[TripChecklistItem] = []
    for idx, item in enumerate(items):
        if item["template_id"] in selected_templates and item["title"] not in existing_titles:
            current_max_order += 1
            obj = TripChecklistItem(
                id=f"chkitem-{uuid.uuid4().hex[:10]}",
                trip_id=trip_id,
                category=cat_map.get(item["category_id"], item["category_id"]),
                title=item["title"],
                is_completed=False,
                is_custom=False,
                template_id=item["template_id"],
                order_index=current_max_order,
            )
            db.add(obj)
            created.append(obj)
            existing_titles.add(item["title"])

    db.flush()
    return created
