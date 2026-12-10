"""Group Expense Splitter and Actual Expense Tracker API routes."""

import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import ensure_trip_access, get_current_user
from app.database import get_db
from app.models import ExpenseShare, Settlement, Trip, TripExpense, TripMember, User
from app.schemas.expense import (
    ExpenseCreate,
    ExpenseOut,
    ExpenseShareOut,
    ExpenseSummaryOut,
    MemberCreate,
    MemberOut,
    SettlementCreate,
    SettlementOut,
)
from app.services.expense_splitter import compute_equal_shares, compute_expense_summary

router = APIRouter(prefix="/api/trips/{trip_id}", tags=["Expenses"])


def _get_trip_or_404(db: Session, trip_id: str, current_user: User) -> Trip:
    trip = db.get(Trip, trip_id)
    if not trip:
        raise HTTPException(status_code=404, detail=f"Trip '{trip_id}' not found.")
    ensure_trip_access(trip, current_user)
    return trip


@router.get("/members", response_model=list[MemberOut])
def list_members(trip_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    trip = _get_trip_or_404(db, trip_id, current_user)
    return trip.members


@router.post("/members", response_model=MemberOut, status_code=201)
def add_member(trip_id: str, payload: MemberCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    _get_trip_or_404(db, trip_id, current_user)
    member = TripMember(
        id=f"mem-{uuid.uuid4().hex[:10]}",
        trip_id=trip_id,
        name=payload.name.strip(),
        email_or_phone=payload.email_or_phone.strip(),
    )
    db.add(member)
    db.commit()
    db.refresh(member)
    return member


@router.delete("/members/{member_id}")
def delete_member(trip_id: str, member_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    _get_trip_or_404(db, trip_id, current_user)
    member = db.get(TripMember, member_id)
    if not member or member.trip_id != trip_id:
        raise HTTPException(status_code=404, detail="Member not found.")
    db.delete(member)
    db.commit()
    return {"deleted": True, "member_id": member_id}


def _expense_to_out(e: TripExpense) -> ExpenseOut:
    return ExpenseOut(
        id=e.id,
        trip_id=e.trip_id,
        title=e.title,
        category_id=e.category_id,
        amount_inr=e.amount_inr,
        paid_by_member_id=e.paid_by_member_id,
        paid_by_name=e.paid_by.name if e.paid_by else "",
        split_method=e.split_method,
        expense_date=e.expense_date,
        notes=e.notes,
        created_at=e.created_at,
        shares=[
            ExpenseShareOut(
                member_id=s.member_id,
                member_name=s.member.name if s.member else "",
                share_amount_inr=s.share_amount_inr,
            )
            for s in e.shares
        ],
    )


@router.get("/expenses", response_model=list[ExpenseOut])
def list_expenses(trip_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    trip = _get_trip_or_404(db, trip_id, current_user)
    return [_expense_to_out(e) for e in trip.expenses]


@router.post("/expenses", response_model=ExpenseOut, status_code=201)
def create_expense(trip_id: str, payload: ExpenseCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    trip = _get_trip_or_404(db, trip_id, current_user)
    member_ids = [m.id for m in trip.members]
    if not member_ids:
        raise HTTPException(status_code=400, detail="Add at least one group member before recording expenses.")
    if payload.paid_by_member_id not in member_ids:
        raise HTTPException(status_code=400, detail="Payer must be a member of this trip.")

    if payload.split_method == "custom":
        if not payload.custom_shares:
            raise HTTPException(status_code=400, detail="Custom split requires custom_shares.")
        total_custom = round(sum(s.share_amount_inr for s in payload.custom_shares), 2)
        if abs(total_custom - payload.amount_inr) > 0.5:
            raise HTTPException(
                status_code=400,
                detail=f"Custom shares sum (INR {total_custom}) must match total expense amount (INR {payload.amount_inr}).",
            )
        shares_tuples = [(s.member_id, round(s.share_amount_inr, 2)) for s in payload.custom_shares]
    else:
        shares_tuples = compute_equal_shares(payload.amount_inr, member_ids)

    exp_id = f"exp-{uuid.uuid4().hex[:10]}"
    expense = TripExpense(
        id=exp_id,
        trip_id=trip_id,
        title=payload.title.strip(),
        category_id=payload.category_id,
        amount_inr=round(payload.amount_inr, 2),
        paid_by_member_id=payload.paid_by_member_id,
        split_method=payload.split_method,
        expense_date=payload.expense_date,
        notes=payload.notes.strip(),
    )
    db.add(expense)
    for mid, share_amt in shares_tuples:
        db.add(ExpenseShare(expense_id=exp_id, member_id=mid, share_amount_inr=share_amt))

    db.commit()
    db.refresh(expense)
    return _expense_to_out(expense)


@router.delete("/expenses/{expense_id}")
def delete_expense(trip_id: str, expense_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    _get_trip_or_404(db, trip_id, current_user)
    exp = db.get(TripExpense, expense_id)
    if not exp or exp.trip_id != trip_id:
        raise HTTPException(status_code=404, detail="Expense not found.")
    db.delete(exp)
    db.commit()
    return {"deleted": True, "expense_id": expense_id}


@router.get("/expenses/summary", response_model=ExpenseSummaryOut)
def get_expense_summary(trip_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    trip = _get_trip_or_404(db, trip_id, current_user)
    return compute_expense_summary(db, trip)


@router.post("/settlements", response_model=SettlementOut, status_code=201)
def record_settlement(trip_id: str, payload: SettlementCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    trip = _get_trip_or_404(db, trip_id, current_user)
    member_map = {m.id: m.name for m in trip.members}
    if payload.from_member_id not in member_map or payload.to_member_id not in member_map:
        raise HTTPException(status_code=400, detail="Both members must belong to this trip.")
    if payload.from_member_id == payload.to_member_id:
        raise HTTPException(status_code=400, detail="Cannot record settlement to the same member.")

    st = Settlement(
        id=f"settle-{uuid.uuid4().hex[:10]}",
        trip_id=trip_id,
        from_member_id=payload.from_member_id,
        to_member_id=payload.to_member_id,
        amount_inr=round(payload.amount_inr, 2),
        settled_date=payload.settled_date,
        notes=payload.notes.strip(),
    )
    db.add(st)
    db.commit()
    db.refresh(st)
    return SettlementOut(
        id=st.id,
        trip_id=st.trip_id,
        from_member_id=st.from_member_id,
        from_member_name=member_map[st.from_member_id],
        to_member_id=st.to_member_id,
        to_member_name=member_map[st.to_member_id],
        amount_inr=st.amount_inr,
        settled_date=st.settled_date,
        notes=st.notes,
    )
