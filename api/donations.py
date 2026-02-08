from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from db.session import get_db
from core.permissions import require_roles
from core.security import get_current_user

from models.user import User, UserRole
from schemas.donation import DonationCreate, DonationOut
from services.donation_service import (
    create_donation,
    list_donations,
    get_donation,
    list_donations_by_campaign,
)

router = APIRouter(prefix="/donations", tags=["donations"])


# -----------------------------
# Auth sanity endpoint
# -----------------------------
@router.get("/me")
def me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "role": current_user.role,
        "is_active": current_user.is_active,
    }


# -----------------------------
# Donor creates donation
# Donor ✅, Admin ✅
# Staff ❌ (optional choice — if you want staff too, add UserRole.staff)
# -----------------------------
@router.post("/", response_model=DonationOut, status_code=201)
def add_donation(
    payload: DonationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.donor, UserRole.staff, UserRole.admin)),
):
    return create_donation(db, payload)



# -----------------------------
# List donations (staff/admin)
# -----------------------------
@router.get("/", response_model=list[DonationOut])
def get_donations(
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.staff, UserRole.admin)),
):
    return list_donations(db, limit=limit, offset=offset)


# -----------------------------
# List donations by campaign (staff/admin)
# -----------------------------
@router.get("/by-campaign/{campaign_id}", response_model=list[DonationOut])
def get_donations_by_campaign(
    campaign_id: int,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.staff, UserRole.admin)),
):
    return list_donations_by_campaign(db, campaign_id=campaign_id, limit=limit, offset=offset)


# -----------------------------
# Read single donation (staff/admin)
# -----------------------------
@router.get("/{donation_id}", response_model=DonationOut)
def read_donation(
    donation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.staff, UserRole.admin)),
):
    return get_donation(db, donation_id=donation_id)