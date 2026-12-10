"""Pydantic schemas for Destinations, Categories, Attractions, Images, and Official Sources."""

from pydantic import BaseModel, ConfigDict


class CategoryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    slug: str
    name: str
    description: str


class OfficialSourceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    organisation_name: str
    website_title: str
    description: str
    url: str
    source_type: str
    verification_status: str
    last_checked: str


class AttractionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    activity_type: str
    recommended_hours: float
    description: str


class ImageOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    image_url: str
    source_url: str
    attribution: str
    license: str
    category_id: str
    is_fallback: int


class DestinationSummaryOut(BaseModel):
    id: str
    name: str
    category_id: str
    category_name: str
    district: str
    region: str
    nearest_hub: str
    approx_hub_distance_km: float
    tagline: str
    peak_season: str
    best_months: list[int]
    entry_fee: dict
    tags: list[str]
    primary_image: ImageOut | None = None


class DestinationDetailOut(DestinationSummaryOut):
    overview: str
    history_summary: str
    cultural_significance: str
    facilities: list[str]
    local_info: dict
    travel_tips: list[str]
    restrictions: list[str]
    seasonal_guidance: dict
    festivals: list[str]
    attractions: list[AttractionOut]
    images: list[ImageOut]
    official_sources: list[OfficialSourceOut]
