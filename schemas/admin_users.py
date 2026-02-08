from pydantic import BaseModel, EmailStr, Field
from models.user import UserRole


class AdminUserCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=72)
    role: UserRole = UserRole.donor


class AdminUserOut(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role: UserRole
    is_active: bool

    class Config:
        from_attributes = True


class AdminUserRoleUpdate(BaseModel):
    role: UserRole
