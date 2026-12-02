"""Travel Checklist ORM model."""

from sqlalchemy import Boolean, Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class TripChecklistItem(Base):
    __tablename__ = "trip_checklist_items"

    id = Column(String, primary_key=True, index=True)
    trip_id = Column(String, ForeignKey("trips.id", ondelete="CASCADE"), nullable=False, index=True)
    category = Column(String, nullable=False)
    title = Column(String, nullable=False)
    is_completed = Column(Boolean, nullable=False, default=False)
    is_custom = Column(Boolean, nullable=False, default=False)
    template_id = Column(String, nullable=False, default="custom")
    order_index = Column(Integer, nullable=False, default=0)

    trip = relationship("Trip", back_populates="checklist_items")
