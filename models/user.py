from datetime import datetime
import enum

from sqlalchemy import Column, Integer, String, Boolean, DateTime
from db.session import Base


class UserRole(str, enum.Enum):
    donor = "donor"
    staff = "staff"
    admin = "admin"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)

    country = Column(String(100), nullable=True)

    # Store role as STRING in SQLite; enforce allowed values in code
    role = Column(String(20), nullable=False, default=UserRole.donor.value)

    is_active = Column(Boolean, default=True, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
