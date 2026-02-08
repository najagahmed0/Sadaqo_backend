from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from db.session import get_db
from core.permissions import require_roles
from models.user import User, UserRole
from schemas.campaign import CampaignCreate, CampaignUpdate, CampaignOut
from services.campaign_service import (
    create_campaign,
    list_campaigns,
    get_campaign,
    update_campaign,
    delete_campaign,
)

router = APIRouter(prefix="/campaigns", tags=["campaigns"])


@router.post("/", response_model=CampaignOut)
def create_new_campaign(
    payload: CampaignCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.staff, UserRole.admin)),
):
    return create_campaign(db, payload, created_by_user_id=current_user.id)


@router.get("/", response_model=list[CampaignOut])
def get_campaigns(
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.donor, UserRole.staff, UserRole.admin)),
):
    return list_campaigns(db, limit=limit, offset=offset)


@router.get("/{campaign_id}", response_model=CampaignOut)
def read_campaign(
    campaign_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.donor, UserRole.staff, UserRole.admin)),
):
    return get_campaign(db, campaign_id)


@router.patch("/{campaign_id}", response_model=CampaignOut)
def edit_campaign(
    campaign_id: int,
    payload: CampaignUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.staff, UserRole.admin)),
):
    return update_campaign(db, campaign_id, payload)


@router.delete("/{campaign_id}")
def remove_campaign(
    campaign_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.admin)),
):
    delete_campaign(db, campaign_id)
    return {"status": "deleted", "campaign_id": campaign_id}
