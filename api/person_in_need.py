from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from db.session import get_db
from core.permissions import require_roles
from models.user import User, UserRole
from schemas.person_in_need import PersonInNeedCreate, PersonInNeedOut
from services.person_in_need_service import (
    create_person_in_need,
    list_people_in_need,
    get_person_in_need,
)

router = APIRouter(prefix="/people-in-need", tags=["people-in-need"])


@router.post("/", response_model=PersonInNeedOut)
def create_person(
    payload: PersonInNeedCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.staff, UserRole.admin)),
):
    return create_person_in_need(db, payload)


@router.get("/", response_model=list[PersonInNeedOut])
def get_people(
    limit: int = Query(50, ge=1, le=2000),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.staff, UserRole.admin)),
):
    return list_people_in_need(db, limit=limit, offset=offset)


@router.get("/{person_id}", response_model=PersonInNeedOut)
def read_person(
    person_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.staff, UserRole.admin)),
):
    return get_person_in_need(db, person_id)
