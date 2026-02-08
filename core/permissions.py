from typing import Callable, Set

from fastapi import Depends, HTTPException, status

from core.security import get_current_user
from models.user import User, UserRole


def require_roles(*allowed_roles: UserRole) -> Callable:
    """
    Usage:
        @router.post(...)
        def endpoint(..., user: User = Depends(require_roles(UserRole.admin))):
            ...
    """

    # Convert Enum roles to string values ("admin", "staff", "donor")
    allowed_values: Set[str] = {r.value for r in allowed_roles}

    def _dependency(current_user: User = Depends(get_current_user)) -> User:
        if not current_user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Inactive user",
            )

        # current_user.role is stored as STRING in DB
        if allowed_values and current_user.role not in allowed_values:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions",
            )

        return current_user

    return _dependency
