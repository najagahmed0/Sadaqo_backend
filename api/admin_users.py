from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from db.session import get_db
from core.permissions import require_roles
from models.user import User, UserRole
from schemas.admin_users import AdminUserCreate, AdminUserOut, AdminUserRoleUpdate
from services.admin_user_service import admin_create_user, admin_set_user_role

router = APIRouter(prefix="/admin/users", tags=["admin-users"])


@router.post("/", response_model=AdminUserOut, status_code=201)
def create_user_as_admin(
    payload: AdminUserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.admin)),
):
    return admin_create_user(db, payload)


@router.patch("/{user_id}/role", response_model=AdminUserOut)
def set_role_as_admin(
    user_id: int,
    payload: AdminUserRoleUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.admin)),
):
    return admin_set_user_role(db, user_id, payload.role)
