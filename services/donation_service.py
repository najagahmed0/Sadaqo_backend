from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from models.donation import Donation
from models.campaign import Campaign
from schemas.donation import DonationCreate


def create_donation(db: Session, payload: DonationCreate) -> Donation:
    campaign = None
    if payload.campaign_id is not None:
        campaign = (
            db.query(Campaign)
            .filter(Campaign.id == payload.campaign_id)
            .first()
        )
        if not campaign:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Campaign not found",
            )
        if not campaign.is_active:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Campaign is not active",
            )

    donation = Donation(
        donor_name=payload.donor_name,
        donor_phone=payload.donor_phone,
        donation_type=payload.donation_type.value,  # Enum -> string
        amount=payload.amount,
        currency=payload.currency,
        description=payload.description,
        campaign_id=payload.campaign_id,
    )

    db.add(donation)

    # Update campaign totals in the same transaction
    if campaign is not None:
        campaign.collected_amount = (campaign.collected_amount or 0.0) + payload.amount
        db.add(campaign)

    db.commit()
    db.refresh(donation)
    return donation


def list_donations(db: Session, limit: int = 50, offset: int = 0) -> list[Donation]:
    return (
        db.query(Donation)
        .order_by(Donation.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )


def get_donation(db: Session, donation_id: int) -> Donation:
    donation = db.query(Donation).filter(Donation.id == donation_id).first()
    if not donation:
        raise HTTPException(status_code=404, detail="Donation not found")
    return donation


def list_donations_by_campaign(db: Session, campaign_id: int, limit: int = 50, offset: int = 0) -> list[Donation]:
    return (
        db.query(Donation)
        .filter(Donation.campaign_id == campaign_id)
        .order_by(Donation.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )
