# schemas/aid_distribution.py

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from schemas.donation import DonationType


class DonationSummary(BaseModel):
    id: int
    donor_name: str
    donation_type: DonationType
    amount: float
    currency: str

    class Config:
        from_attributes = True


class PersonInNeedSummary(BaseModel):
    id: int
    full_name: str
    location: str
    need_type: str
    status: str

    class Config:
        from_attributes = True


class AidDistributionCreate(BaseModel):
    donation_id: int = Field(..., gt=0)
    person_in_need_id: int = Field(..., gt=0)
    notes: Optional[str] = Field(default=None, max_length=500)


class AidDistributionOut(BaseModel):
    id: int

    donation_id: int
    person_in_need_id: int

    donation: DonationSummary
    person_in_need: PersonInNeedSummary

    notes: Optional[str]
    distributed_at: datetime

    class Config:
        from_attributes = True
