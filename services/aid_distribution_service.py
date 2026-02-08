from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException, status

from models.aid_distribution import AidDistribution
from models.donation import Donation
from models.person_in_need import PersonInNeed
from schemas.aid_distribution import AidDistributionCreate


def create_distribution(db: Session, payload: AidDistributionCreate) -> AidDistribution:
    # 1) Check donation exists
    donation = db.query(Donation).filter(Donation.id == payload.donation_id).first()
    if not donation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Donation with id={payload.donation_id} not found",
        )

    # 2) Check person exists
    person = db.query(PersonInNeed).filter(PersonInNeed.id == payload.person_in_need_id).first()
    if not person:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"PersonInNeed with id={payload.person_in_need_id} not found",
        )

    # 3) Prevent distributing same donation twice (service-level uniqueness)
    existing = (
        db.query(AidDistribution)
        .filter(AidDistribution.donation_id == payload.donation_id)
        .first()
    )
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This donation has already been distributed.",
        )

    # 4) Create distribution
    distribution = AidDistribution(
        donation_id=payload.donation_id,
        person_in_need_id=payload.person_in_need_id,
        notes=payload.notes,
    )
    db.add(distribution)
    db.commit()

    # 5) Reload with relationships (important for response_model)
    distribution = (
        db.query(AidDistribution)
        .options(
            joinedload(AidDistribution.donation),
            joinedload(AidDistribution.person_in_need),
        )
        .filter(AidDistribution.id == distribution.id)
        .first()
    )

    return distribution


def list_distributions(db: Session, limit: int = 50, offset: int = 0) -> list[AidDistribution]:
    return (
        db.query(AidDistribution)
        .options(
            joinedload(AidDistribution.donation),
            joinedload(AidDistribution.person_in_need),
        )
        .order_by(AidDistribution.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )


def list_distributions_by_donation(
    db: Session, donation_id: int, limit: int = 50, offset: int = 0
) -> list[AidDistribution]:
    return (
        db.query(AidDistribution)
        .options(
            joinedload(AidDistribution.donation),
            joinedload(AidDistribution.person_in_need),
        )
        .filter(AidDistribution.donation_id == donation_id)
        .order_by(AidDistribution.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )


def list_distributions_by_person(
    db: Session, person_in_need_id: int, limit: int = 50, offset: int = 0
) -> list[AidDistribution]:
    return (
        db.query(AidDistribution)
        .options(
            joinedload(AidDistribution.donation),
            joinedload(AidDistribution.person_in_need),
        )
        .filter(AidDistribution.person_in_need_id == person_in_need_id)
        .order_by(AidDistribution.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )