from sqlalchemy import Column, Integer, ForeignKey, String, DateTime, UniqueConstraint
from datetime import datetime
from sqlalchemy.orm import relationship
from db.session import Base

class AidDistribution(Base):
    __tablename__ = "aid_distributions"


    id = Column(Integer, primary_key=True, index=True)
    donation_id = Column(Integer, ForeignKey("donations.id"), nullable=False)
    person_in_need_id = Column(Integer, ForeignKey("people_in_need.id"), nullable=False)
    notes = Column(String(500), nullable=True)
    distributed_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    donation = relationship("Donation", back_populates="distributions")
    person_in_need = relationship("PersonInNeed", back_populates="distributions")
