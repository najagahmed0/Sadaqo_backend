from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class DonationType(str, Enum):
    money = "money"
    food = "food"
    clothes = "clothes"
    medicine = "medicine"
    other = "other"


class DonationCreate(BaseModel):
    donor_name: str = Field(..., min_length=2, max_length=100)
    donor_phone: Optional[str] = Field(default=None, max_length=30)
    donation_type: DonationType
    amount: float = Field(..., gt=0)
    currency: str = Field(..., min_length=3, max_length=10)
    description: Optional[str] = Field(default=None, max_length=500)

    # NEW
    campaign_id: Optional[int] = None


class DonationOut(BaseModel):
    id: int
    donor_name: str
    donor_phone: Optional[str]
    donation_type: DonationType
    amount: float
    currency: str
    description: Optional[str]

    # NEW
    campaign_id: Optional[int]

    created_at: datetime

    class Config:
        from_attributes = True
