from datetime import datetime

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from db.session import Base


class Donation(Base):
    __tablename__ = "donations"

    id = Column(Integer, primary_key=True, index=True)
    donor_name = Column(String(100), nullable=False)
    donor_phone = Column(String(30), nullable=True)
    donation_type = Column(String(50), nullable=False)
    amount = Column(Float, nullable=False)
    currency = Column(String(10), nullable=False)
    description = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    campaign_id = Column(Integer, ForeignKey("campaigns.id"), nullable=True)

    # Campaign relationship
    campaign = relationship("Campaign", back_populates="donations")

    # IMPORTANT: must exist because AidDistribution uses back_populates="donation"
    distributions = relationship(
        "AidDistribution",
        back_populates="donation",
        cascade="all, delete-orphan",
    )
