"""Comprehensive pytest suite for MahaYatra backend routers, database persistence, budget math, expense splitting, PDF generation, and RAG search."""

import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.database import SessionLocal
from app.main import health_check
from app.models import User
from app.routers import calendar, checklists, destinations, expenses, gallery, knowledge, reports, trips
from app.schemas.expense import ChecklistItemCreate, ChecklistItemUpdate, ExpenseCreate, MemberCreate, SettlementCreate
from app.schemas.trip import TripGenerateRequest, TripUpdateRequest
from app.services.seed_service import seed_reference_data


def _get_db():
    db = SessionLocal()
    seed_reference_data(db)
    return db


def test_health_and_destinations_count():
    res = health_check()
    assert res["status"] == "ok"

    db = _get_db()
    try:
        dests = destinations.list_destinations(q="", category_id="", region="", district="", month=None, db=db)
        assert len(dests) == 75
        assert len({d.id for d in dests}) == 75

        cats = destinations.list_categories(db=db)
        assert len(cats) == 9
    finally:
        db.close()


def test_destination_detail_and_official_sources():
    db = _get_db()
    try:
        d = destinations.get_destination_detail("dest-ajanta-caves", db=db)
        assert d.name == "Ajanta Caves"
        assert d.entry_fee["verification_status"] == "verified"
        assert d.entry_fee["indian_adult_inr"] == 40
        assert len(d.official_sources) >= 1
        assert any("asi.nic.in" in s.url or "culture.gov.in" in s.url for s in d.official_sources)
    finally:
        db.close()


def test_unverified_entry_fee_not_treated_as_free():
    db = _get_db()
    try:
        body = trips.preview_trip_plan(
            TripGenerateRequest(
                title="Ratnagiri Unverified Fee Test",
                starting_location="Bengaluru, Karnataka",
                destination_ids=["dest-kanheri-caves", "dest-ajanta-caves"],
                start_date="2026-12-10",
                duration_days=3,
                travellers_count=2,
                travel_mode="train",
                preference_tier="standard",
                interests=["heritage"],
                available_budget_inr=25000,
            ),
            db=db,
        )
        budget = body["budget"]
        assert budget["entry_fees_inr"] == 80.0
        unverified = budget["breakdown_metadata"]["entry_fee_verification"]["unverified_sites"]
        assert any(u["destination_id"] == "dest-kanheri-caves" for u in unverified)
        titles = [item["title"] for item in body["itinerary_items"]]
        assert len(titles) == len(set(titles))
    finally:
        db.close()


def test_full_trip_lifecycle_expenses_checklist_calendar_pdf():
    db = _get_db()
    trip_id = None
    demo_user = db.get(User, "usr-demo-user")
    assert demo_user is not None
    try:
        # 1. Create & save trip
        trip = trips.create_and_save_trip(
            TripGenerateRequest(
                title="Ellora & Ajanta Heritage Tour",
                starting_location="Pune, Maharashtra",
                destination_ids=["dest-ellora-caves", "dest-ajanta-caves"],
                start_date="2026-12-15",
                duration_days=3,
                travellers_count=2,
                travel_mode="car",
                preference_tier="standard",
                interests=["heritage", "murals"],
                available_budget_inr=20000,
            ),
            db=db,
            current_user=demo_user,
        )
        trip_id = trip.id
        assert len(trip.itinerary_items) >= 3

        # 2. Update trip status
        updated = trips.update_trip(trip_id, TripUpdateRequest(notes="Verified test note"), db=db, current_user=demo_user)
        assert updated.notes == "Verified test note"

        # 3. Duplicate trip & check Calendar overlap detection
        dup = trips.duplicate_trip(trip_id, db=db, current_user=demo_user)
        cal = calendar.list_calendar_events(month="", db=db, current_user=demo_user)
        matching = [e for e in cal["events"] if e["trip_id"] in (trip_id, dup.id)]
        assert len(matching) == 2
        assert all(e["has_overlap"] is True for e in matching)
        trips.delete_trip(dup.id, db=db, current_user=demo_user)

        # 4. Group Expense Splitter: add 2 members, record expense, check balances & settlement
        m1 = expenses.add_member(trip_id, MemberCreate(name="Aarav"), db=db, current_user=demo_user)
        m2 = expenses.add_member(trip_id, MemberCreate(name="Meera"), db=db, current_user=demo_user)

        expenses.create_expense(
            trip_id,
            ExpenseCreate(
                title="Hotel Stay",
                category_id="expcat-accommodation",
                amount_inr=3000,
                paid_by_member_id=m1.id,
                split_method="equal",
                expense_date="2026-12-15",
            ),
            db=db,
            current_user=demo_user,
        )
        summary = expenses.get_expense_summary(trip_id, db=db, current_user=demo_user)
        assert summary["total_actual_spent_inr"] == 3000.0
        assert len(summary["suggested_settlements"]) == 1
        s = summary["suggested_settlements"][0]
        assert s["from_member_id"] == m2.id
        assert s["to_member_id"] == m1.id
        assert s["amount_inr"] == 1500.0

        expenses.record_settlement(
            trip_id,
            SettlementCreate(
                from_member_id=m2.id,
                to_member_id=m1.id,
                amount_inr=1500,
                settled_date="2026-12-16",
            ),
            db=db,
            current_user=demo_user,
        )
        summary2 = expenses.get_expense_summary(trip_id, db=db, current_user=demo_user)
        assert len(summary2["suggested_settlements"]) == 0

        # 5. Checklist
        chk_list = checklists.get_trip_checklist(trip_id, db=db, current_user=demo_user)
        assert len(chk_list) >= 5
        toggled = checklists.update_checklist_item(chk_list[0].id, ChecklistItemUpdate(is_completed=True), db=db, current_user=demo_user)
        assert toggled.is_completed is True

        custom_item = checklists.add_custom_checklist_item(
            trip_id,
            ChecklistItemCreate(category="Personal", title="Carry Torch"),
            db=db,
            current_user=demo_user,
        )
        assert custom_item.is_custom is True

        # 6. PDF Report Generation
        pdf_resp = reports.download_trip_report_pdf(trip_id, db=db, current_user=demo_user)
        pdf_path = Path(pdf_resp.path)
        assert pdf_path.exists()
        assert pdf_path.read_bytes()[:4] == b"%PDF"
    finally:
        if trip_id:
            trips.delete_trip(trip_id, db=db, current_user=demo_user)
        db.close()


def test_gallery_and_knowledge_search():
    db = _get_db()
    try:
        # Check all 75 destination images in Explorer & Gallery
        dests = destinations.list_destinations(q="", category_id="", region="", district="", month=None, db=db)
        assert len(dests) == 75
        seen_urls = set()
        for d in dests:
            assert d.primary_image is not None
            seen_urls.add(d.primary_image.image_url)
            if d.primary_image.is_fallback == 0:
                photo_resp = gallery.get_destination_photo(d.id, db=db)
                photo_path = Path(photo_resp.path)
                assert photo_path.exists()
                assert photo_path.stat().st_size > 2000
            else:
                svg_resp = gallery.get_destination_svg(d.id, db=db)
                assert svg_resp.status_code == 200
                assert b"<svg" in svg_resp.body
                assert html.escape(d.name).encode("utf-8") in svg_resp.body
        assert len(seen_urls) == 75  # zero duplicate images

        g_verified = gallery.list_gallery(category_id="", verified_only=True, db=db)
        assert g_verified["total"] == 24

        # Check all 9 category fallbacks
        for c in destinations.list_categories(db=db):
            fb = gallery.get_category_fallback_svg(c.id)
            assert fb.status_code == 200
            assert b"<svg" in fb.body

        g = gallery.list_gallery(category_id="", verified_only=False, db=db)
        assert g["total"] == 75

        ks = knowledge.search_knowledge(q="UNESCO Buddhist murals Ajanta", top_k=3)
        assert len(ks["results"]) >= 1
        assert ks["results"][0]["destination_id"] == "dest-ajanta-caves"
    finally:
        db.close()


def test_smart_planner_pocket_friendly_budget_cases():
    db = _get_db()
    try:
        # Case 1: Low budget (insufficient for car + standard tier)
        low = trips.preview_trip_plan(
            TripGenerateRequest(
                title="Low Budget Test",
                starting_location="Pune, Maharashtra",
                destination_ids=["dest-ajanta-caves", "dest-ellora-caves"],
                start_date="2026-12-20",
                duration_days=3,
                travellers_count=2,
                travel_mode="car",
                preference_tier="standard",
                interests=["heritage"],
                available_budget_inr=3000,
            ),
            db=db,
        )
        b_low = low["budget"]
        cat_sum = round(
            b_low["transportation_inr"]
            + b_low["accommodation_inr"]
            + b_low["food_inr"]
            + b_low["entry_fees_inr"]
            + b_low["activities_inr"]
            + b_low["miscellaneous_inr"],
            2,
        )
        assert b_low["total_estimated_inr"] == cat_sum
        assert b_low["per_person_inr"] == round(cat_sum / 2, 2)
        pfa = b_low["breakdown_metadata"]["pocket_friendly_analysis"]
        assert pfa["is_within_budget"] is False
        assert pfa["shortfall_inr"] > 0
        assert "exceeds your available budget" in pfa["insufficiency_reason"]
        assert len(pfa["affordable_alternatives"]) >= 2

        # Case 2: High budget (sufficient)
        high = trips.preview_trip_plan(
            TripGenerateRequest(
                title="High Budget Test",
                starting_location="Mumbai, Maharashtra",
                destination_ids=["dest-raigad-fort"],
                start_date="2026-12-22",
                duration_days=2,
                travellers_count=4,
                travel_mode="train",
                preference_tier="budget",
                interests=["trekking"],
                available_budget_inr=50000,
            ),
            db=db,
        )
        b_high = high["budget"]
        cat_sum_high = round(
            b_high["transportation_inr"]
            + b_high["accommodation_inr"]
            + b_high["food_inr"]
            + b_high["entry_fees_inr"]
            + b_high["activities_inr"]
            + b_high["miscellaneous_inr"],
            2,
        )
        assert b_high["total_estimated_inr"] == cat_sum_high
        assert b_high["per_person_inr"] == round(cat_sum_high / 4, 2)
        assert b_high["breakdown_metadata"]["pocket_friendly_analysis"]["is_within_budget"] is True
        assert b_high["remaining_budget_inr"] > 0
    finally:
        db.close()
