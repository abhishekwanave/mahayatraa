"""Destination, Category, Attraction, Image, and Official Source ORM models."""

from sqlalchemy import Column, Float, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.orm import relationship

from app.database import Base


class DestinationCategory(Base):
    __tablename__ = "destination_categories"

    id = Column(String, primary_key=True, index=True)
    slug = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=False)

    destinations = relationship("Destination", back_populates="category")


class OfficialSource(Base):
    __tablename__ = "official_sources"

    id = Column(String, primary_key=True, index=True)
    organisation_name = Column(String, nullable=False)
    website_title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    url = Column(String, nullable=False)
    source_type = Column(String, nullable=False)
    verification_status = Column(String, nullable=False)
    last_checked = Column(String, nullable=False)


class Destination(Base):
    __tablename__ = "destinations"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    category_id = Column(String, ForeignKey("destination_categories.id"), nullable=False, index=True)
    district = Column(String, nullable=False, index=True)
    region = Column(String, nullable=False, index=True)
    nearest_hub = Column(String, nullable=False)
    approx_hub_distance_km = Column(Float, nullable=False)
    tagline = Column(String, nullable=False)
    overview = Column(Text, nullable=False)
    history_summary = Column(Text, nullable=False)
    cultural_significance = Column(Text, nullable=False)
    facilities_json = Column(JSON, nullable=False, default=list)
    local_info_json = Column(JSON, nullable=False, default=dict)
    travel_tips_json = Column(JSON, nullable=False, default=list)
    restrictions_json = Column(JSON, nullable=False, default=list)
    best_months_json = Column(JSON, nullable=False, default=list)
    peak_season = Column(String, nullable=False)
    seasonal_guidance_json = Column(JSON, nullable=False, default=dict)
    festivals_json = Column(JSON, nullable=False, default=list)
    entry_fee_json = Column(JSON, nullable=False, default=dict)
    source_ids_json = Column(JSON, nullable=False, default=list)
    tags_json = Column(JSON, nullable=False, default=list)

    category = relationship("DestinationCategory", back_populates="destinations")
    attractions = relationship("DestinationAttraction", back_populates="destination", cascade="all, delete-orphan")
    images = relationship("DestinationImage", back_populates="destination", cascade="all, delete-orphan")


class DestinationAttraction(Base):
    __tablename__ = "destination_attractions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    destination_id = Column(String, ForeignKey("destinations.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String, nullable=False)
    activity_type = Column(String, nullable=False)
    recommended_hours = Column(Float, nullable=False)
    description = Column(Text, nullable=False)

    destination = relationship("Destination", back_populates="attractions")


class DestinationImage(Base):
    __tablename__ = "destination_images"

    id = Column(Integer, primary_key=True, autoincrement=True)
    destination_id = Column(String, ForeignKey("destinations.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String, nullable=False)
    image_url = Column(String, nullable=False)
    source_url = Column(String, nullable=False)
    attribution = Column(String, nullable=False)
    license = Column(String, nullable=False)
    category_id = Column(String, nullable=False)
    is_fallback = Column(Integer, nullable=False, default=0)

    destination = relationship("Destination", back_populates="images")
