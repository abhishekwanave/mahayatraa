"""Group Expense Splitter and Actual Expense Tracker ORM models."""

from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database import Base


class TripMember(Base):
    __tablename__ = "trip_members"

    id = Column(String, primary_key=True, index=True)
    trip_id = Column(String, ForeignKey("trips.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String, nullable=False)
    email_or_phone = Column(String, nullable=False, default="")

    trip = relationship("Trip", back_populates="members")


class TripExpense(Base):
    __tablename__ = "trip_expenses"

    id = Column(String, primary_key=True, index=True)
    trip_id = Column(String, ForeignKey("trips.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String, nullable=False)
    category_id = Column(String, nullable=False)  # expcat-transport, expcat-accommodation, etc.
    amount_inr = Column(Float, nullable=False)
    paid_by_member_id = Column(String, ForeignKey("trip_members.id", ondelete="CASCADE"), nullable=False)
    split_method = Column(String, nullable=False, default="equal")  # equal | custom
    expense_date = Column(String, nullable=False)
    notes = Column(Text, nullable=False, default="")
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    trip = relationship("Trip", back_populates="expenses")
    paid_by = relationship("TripMember")
    shares = relationship("ExpenseShare", back_populates="expense", cascade="all, delete-orphan")


class ExpenseShare(Base):
    __tablename__ = "expense_shares"

    id = Column(Integer, primary_key=True, autoincrement=True)
    expense_id = Column(String, ForeignKey("trip_expenses.id", ondelete="CASCADE"), nullable=False, index=True)
    member_id = Column(String, ForeignKey("trip_members.id", ondelete="CASCADE"), nullable=False)
    share_amount_inr = Column(Float, nullable=False)

    expense = relationship("TripExpense", back_populates="shares")
    member = relationship("TripMember")


class Settlement(Base):
    __tablename__ = "settlements"

    id = Column(String, primary_key=True, index=True)
    trip_id = Column(String, ForeignKey("trips.id", ondelete="CASCADE"), nullable=False, index=True)
    from_member_id = Column(String, ForeignKey("trip_members.id", ondelete="CASCADE"), nullable=False)
    to_member_id = Column(String, ForeignKey("trip_members.id", ondelete="CASCADE"), nullable=False)
    amount_inr = Column(Float, nullable=False)
    settled_date = Column(String, nullable=False)
    notes = Column(Text, nullable=False, default="")

    trip = relationship("Trip", back_populates="settlements")
    from_member = relationship("TripMember", foreign_keys=[from_member_id])
    to_member = relationship("TripMember", foreign_keys=[to_member_id])
