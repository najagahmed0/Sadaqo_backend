from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone
from typing import Optional, Dict, Any

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session

from db.session import get_db
from models.user import User


# ---------- OAuth2 ----------
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# ---------- Password hashing ----------
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


# ---------- JWT settings ----------
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))

if not SECRET_KEY:
    # Make sure you created a .env with SECRET_KEY and you call load_dotenv() in main.py
    raise RuntimeError("SECRET_KEY is not set")


def create_access_token(
    data: Dict[str, Any] | None = None,
    *,
    subject: str | int | None = None,
    expires_delta: Optional[timedelta] = None,
) -> str:
    """
    Create a JWT.
    - If `subject` is provided, it will be set as the 'sub' claim (stringified).
    - Any extra `data` will be merged into the payload.
    """
    payload: Dict[str, Any] = {}
    if data:
        payload.update(data)

    if subject is not None:
        payload["sub"] = str(subject)

    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    payload.update({"exp": expire})

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme),
) -> User:
    """
    Reads the JWT, accepts either:
      - sub = user id (as string), or
      - sub = user email
    and returns the matching user. Raises 401 if invalid.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        sub = payload.get("sub")
        if sub is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user: Optional[User] = None

    # If 'sub' looks like an integer, treat as user id; otherwise treat as email
    if isinstance(sub, str) and sub.isdigit():
        user = db.query(User).filter(User.id == int(sub)).first()
    else:
        user = db.query(User).filter(User.email == sub).first()

    if user is None:
        raise credentials_exception

    return user
