from sqlalchemy.orm import Session
from fastapi import HTTPException

from core.security import hash_password
from models.user import User, UserRole
from schemas.admin_users import AdminUserCreate


def admin_create_user(db: Session, payload: AdminUserCreate) -> User:
    existing = db.query(User).filter(User.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")

    user = User(
        full_name=payload.full_name,
        email=payload.email.lower().strip(),
        password_hash=hash_password(payload.password),
        role=payload.role,
        is_active=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def admin_set_user_role(db: Session, user_id: int, new_role: UserRole) -> User:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.role = new_role
    db.commit()
    db.refresh(user)
    return user
