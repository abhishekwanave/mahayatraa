"""Pydantic schemas for Smart Trip Planner, My Trips, and Budget Calculator."""

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class TripGenerateRequest(BaseModel):
    title: str = Field(..., min_length=2, max_length=120)
    starting_location: str = Field(..., min_length=2, max_length=120)
    destination_ids: list[str] = Field(..., min_length=1)
    start_date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    duration_days: int = Field(..., ge=1, le=30)
    travellers_count: int = Field(..., ge=1, le=50)
    travel_mode: str = Field(default="train")
    preference_tier: str = Field(default="standard")
    interests: list[str] = Field(default_factory=list)
    available_budget_inr: float = Field(default=0.0, ge=0.0)
    distance_estimate_km: float | None = Field(default=None, ge=0.0)
    notes: str = Field(default="")


class ItineraryItemIn(BaseModel):
    day_number: int = Field(..., ge=1, le=30)
    order_index: int = Field(default=0, ge=0)
    destination_id: str
    title: str = Field(..., min_length=1)
    activity_type: str = Field(default="heritage_sightseeing")
    time_slot: str = Field(default="Morning")
    duration_hours: float = Field(default=1.5, gt=0.0, le=12.0)
    notes: str = Field(default="")


class ItineraryItemOut(ItineraryItemIn):
    model_config = ConfigDict(from_attributes=True)

    id: int
    destination_name: str = ""


class TripUpdateRequest(BaseModel):
    title: str | None = None
    starting_location: str | None = None
    start_date: str | None = None
    duration_days: int | None = Field(default=None, ge=1, le=30)
    travellers_count: int | None = Field(default=None, ge=1, le=50)
    travel_mode: str | None = None
    preference_tier: str | None = None
    interests: list[str] | None = None
    available_budget_inr: float | None = Field(default=None, ge=0.0)
    distance_estimate_km: float | None = Field(default=None, ge=0.0)
    status: str | None = None
    notes: str | None = None
    destination_ids: list[str] | None = None
    itinerary_items: list[ItineraryItemIn] | None = None


class BudgetBreakdownOut(BaseModel):
    transportation_inr: float
    accommodation_inr: float
    food_inr: float
    entry_fees_inr: float
    activities_inr: float
    miscellaneous_inr: float
    total_estimated_inr: float
    per_person_inr: float
    actual_spent_inr: float = 0.0
    remaining_budget_inr: float = 0.0
    breakdown_metadata: dict = {}


class TripDestinationOut(BaseModel):
    destination_id: str
    name: str
    district: str
    category_id: str
    order_index: int


class TripOut(BaseModel):
    id: str
    title: str
    starting_location: str
    start_date: str
    end_date: str
    duration_days: int
    travellers_count: int
    travel_mode: str
    preference_tier: str
    interests: list[str]
    available_budget_inr: float
    distance_estimate_km: float
    status: str
    notes: str
    created_at: datetime
    updated_at: datetime
    destinations: list[TripDestinationOut]
    itinerary_items: list[ItineraryItemOut]
    budget: BudgetBreakdownOut | None = None
