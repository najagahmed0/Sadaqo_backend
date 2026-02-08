from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from db.session import get_db
from core.permissions import require_roles
from models.user import User, UserRole
from schemas.aid_distribution import AidDistributionCreate, AidDistributionOut
from services.aid_distribution_service import (
    create_distribution,
    list_distributions,
    list_distributions_by_donation,
    list_distributions_by_person,
)

router = APIRouter(prefix="/aid-distributions", tags=["aid-distributions"])


@router.post("/", response_model=AidDistributionOut, status_code=201)
def distribute_aid(
    payload: AidDistributionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.staff, UserRole.admin)),
):
    return create_distribution(db, payload)


@router.get("/", response_model=list[AidDistributionOut])
def get_distributions(
    limit: int = Query(50, ge=1, le=2000),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.staff, UserRole.admin)),
):
    return list_distributions(db, limit=limit, offset=offset)


@router.get("/by-donation/{donation_id}", response_model=list[AidDistributionOut])
def get_distributions_by_donation(
    donation_id: int,
    limit: int = Query(50, ge=1, le=2000),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.staff, UserRole.admin)),
):
    return list_distributions_by_donation(db, donation_id=donation_id, limit=limit, offset=offset)


@router.get("/by-person/{person_in_need_id}", response_model=list[AidDistributionOut])
def get_distributions_by_person(
    person_in_need_id: int,
    limit: int = Query(50, ge=1, le=2000),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.staff, UserRole.admin)),
):
    return list_distributions_by_person(db, person_in_need_id=person_in_need_id, limit=limit, offset=offset)
