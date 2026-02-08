from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from models.campaign import Campaign
from schemas.campaign import CampaignCreate, CampaignUpdate


def create_campaign(db: Session, payload: CampaignCreate, created_by_user_id: int) -> Campaign:
    campaign = Campaign(
        title=payload.title,
        description=payload.description,
        goal_amount=payload.goal_amount,
        collected_amount=0.0,
        start_date=payload.start_date,
        end_date=payload.end_date,
        is_active=True if payload.is_active is None else payload.is_active,
        created_by=created_by_user_id,
    )

    db.add(campaign)
    db.commit()
    db.refresh(campaign)
    return campaign


def list_campaigns(db: Session, limit: int = 50, offset: int = 0) -> list[Campaign]:
    return (
        db.query(Campaign)
        .order_by(Campaign.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )


def get_campaign(db: Session, campaign_id: int) -> Campaign:
    campaign = db.query(Campaign).filter(Campaign.id == campaign_id).first()
    if not campaign:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Campaign not found")
    return campaign


def update_campaign(db: Session, campaign_id: int, payload: CampaignUpdate) -> Campaign:
    campaign = get_campaign(db, campaign_id)

    # Update only fields provided
    data = payload.model_dump(exclude_unset=True)

    for key, value in data.items():
        if key == "collected_amount" and value < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Collected amount cannot be negative"
            )
        setattr(campaign, key, value)
        
    db.commit()
    db.refresh(campaign)
    return campaign


def delete_campaign(db: Session, campaign_id: int) -> None:
    campaign = get_campaign(db, campaign_id)
    db.delete(campaign)
    db.commit()
