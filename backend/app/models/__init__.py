"""Export all ORM models for SQLAlchemy metadata creation."""

from app.models.destination import (
    Destination,
    DestinationAttraction,
    DestinationCategory,
    DestinationImage,
    OfficialSource,
)
from app.models.trip import ItineraryItem, Trip, TripBudget, TripDestination
from app.models.expense import ExpenseShare, Settlement, TripExpense, TripMember
from app.models.checklist import TripChecklistItem
from app.models.user import User

__all__ = [
    "User",
    "DestinationCategory",
    "OfficialSource",
    "Destination",
    "DestinationAttraction",
    "DestinationImage",
    "Trip",
    "TripDestination",
    "ItineraryItem",
    "TripBudget",
    "TripMember",
    "TripExpense",
    "ExpenseShare",
    "Settlement",
    "TripChecklistItem",
]
