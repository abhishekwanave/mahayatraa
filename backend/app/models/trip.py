"""Trip, TripDestination, ItineraryItem, and TripBudget ORM models."""

from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.orm import relationship

from app.database import Base


class Trip(Base):
    __tablename__ = "trips"

    id = Column(String, primary_key=True, index=True)
    owner_user_id = Column(String, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    title = Column(String, nullable=False)
    starting_location = Column(String, nullable=False)
    start_date = Column(String, nullable=False)  # ISO YYYY-MM-DD
    end_date = Column(String, nullable=False)    # ISO YYYY-MM-DD
    duration_days = Column(Integer, nullable=False)
    travellers_count = Column(Integer, nullable=False, default=1)
    travel_mode = Column(String, nullable=False, default="train")
    preference_tier = Column(String, nullable=False, default="standard")
    interests_json = Column(JSON, nullable=False, default=list)
    available_budget_inr = Column(Float, nullable=False, default=0.0)
    distance_estimate_km = Column(Float, nullable=False, default=0.0)
    status = Column(String, nullable=False, default="upcoming")  # upcoming | completed | active
    notes = Column(Text, nullable=False, default="")
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    destinations = relationship("TripDestination", back_populates="trip", cascade="all, delete-orphan", order_by="TripDestination.order_index")
    itinerary_items = relationship("ItineraryItem", back_populates="trip", cascade="all, delete-orphan", order_by="ItineraryItem.day_number, ItineraryItem.order_index")
    budget = relationship("TripBudget", back_populates="trip", uselist=False, cascade="all, delete-orphan")
    members = relationship("TripMember", back_populates="trip", cascade="all, delete-orphan")
    expenses = relationship("TripExpense", back_populates="trip", cascade="all, delete-orphan", order_by="TripExpense.expense_date.desc()")
    settlements = relationship("Settlement", back_populates="trip", cascade="all, delete-orphan")
    checklist_items = relationship("TripChecklistItem", back_populates="trip", cascade="all, delete-orphan")


class TripDestination(Base):
    __tablename__ = "trip_destinations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    trip_id = Column(String, ForeignKey("trips.id", ondelete="CASCADE"), nullable=False, index=True)
    destination_id = Column(String, ForeignKey("destinations.id"), nullable=False)
    order_index = Column(Integer, nullable=False, default=0)

    trip = relationship("Trip", back_populates="destinations")
    destination = relationship("Destination")


class ItineraryItem(Base):
    __tablename__ = "itinerary_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    trip_id = Column(String, ForeignKey("trips.id", ondelete="CASCADE"), nullable=False, index=True)
    day_number = Column(Integer, nullable=False)
    order_index = Column(Integer, nullable=False, default=0)
    destination_id = Column(String, ForeignKey("destinations.id"), nullable=False)
    title = Column(String, nullable=False)
    activity_type = Column(String, nullable=False, default="heritage_sightseeing")
    time_slot = Column(String, nullable=False, default="Morning")
    duration_hours = Column(Float, nullable=False, default=1.5)
    notes = Column(Text, nullable=False, default="")

    trip = relationship("Trip", back_populates="itinerary_items")
    destination = relationship("Destination")


class TripBudget(Base):
    __tablename__ = "trip_budgets"

    id = Column(Integer, primary_key=True, autoincrement=True)
    trip_id = Column(String, ForeignKey("trips.id", ondelete="CASCADE"), unique=True, nullable=False)
    transportation_inr = Column(Float, nullable=False, default=0.0)
    accommodation_inr = Column(Float, nullable=False, default=0.0)
    food_inr = Column(Float, nullable=False, default=0.0)
    entry_fees_inr = Column(Float, nullable=False, default=0.0)
    activities_inr = Column(Float, nullable=False, default=0.0)
    miscellaneous_inr = Column(Float, nullable=False, default=0.0)
    total_estimated_inr = Column(Float, nullable=False, default=0.0)
    per_person_inr = Column(Float, nullable=False, default=0.0)
    breakdown_metadata_json = Column(JSON, nullable=False, default=dict)

    trip = relationship("Trip", back_populates="budget")
