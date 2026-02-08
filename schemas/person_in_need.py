from typing import Optional
from pydantic import BaseModel, Field


class PersonInNeedCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    location: str = Field(..., min_length=2, max_length=100)
    need_type: str = Field(..., min_length=2, max_length=50)
    status: Optional[str] = Field(default="waiting", max_length=50)


class PersonInNeedOut(BaseModel):
    id: int
    full_name: str
    location: str
    need_type: str
    status: str

    class Config:
        from_attributes = True
