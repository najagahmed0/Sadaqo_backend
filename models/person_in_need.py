# models/person_in_need.py

from datetime import datetime

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship

from db.session import Base


class PersonInNeed(Base):
    __tablename__ = "people_in_need"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(100), nullable=False)
    location = Column(String(150), nullable=False)
    need_type = Column(String(50), nullable=False)   # food/voucher/medicine/etc
    status = Column(String(30), default="waiting", nullable=False)

    # If you reference created_at anywhere in queries/schemas, you MUST have it here.
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    distributions = relationship(
    "AidDistribution",
    back_populates="person_in_need",
    cascade="all, delete-orphan",
)

