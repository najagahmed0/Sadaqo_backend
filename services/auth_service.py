from sqlalchemy.orm import Session

from core.security import hash_password, verify_password, create_access_token
from models.user import User
from schemas.auth import UserCreate


def create_user(db: Session, user_in: UserCreate) -> User:
    email = user_in.email.lower().strip()

    existing = db.query(User).filter(User.email == email).first()
    if existing:
        raise ValueError("Email already registered")

    user = User(
        full_name=user_in.full_name.strip(),
        email=email,
        password_hash=hash_password(user_in.password),
        role="user",
        is_active=True,
    )

    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def login_user(db: Session, email: str, password: str) -> str:
    email = email.lower().strip()

    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise ValueError("Invalid email or password")

    if not user.is_active:
        raise ValueError("User is disabled")

    if not verify_password(password, user.password_hash):
        raise ValueError("Invalid email or password")

    # Token payload (keep it small)
    token = create_access_token({"sub": str(user.id)})
    return token
