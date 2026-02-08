from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from models.person_in_need import PersonInNeed
from schemas.person_in_need import PersonInNeedCreate


def create_person_in_need(db: Session, payload: PersonInNeedCreate) -> PersonInNeed:
    person = PersonInNeed(
        full_name=payload.full_name,
        location=payload.location,
        need_type=payload.need_type,
        status=payload.status or "waiting",
    )
    db.add(person)
    db.commit()
    db.refresh(person)
    return person


def list_people_in_need(db: Session, limit: int = 50, offset: int = 0) -> list[PersonInNeed]:
    return (
        db.query(PersonInNeed)
        .order_by(PersonInNeed.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )


def get_person_in_need(db: Session, person_id: int) -> PersonInNeed:
    person = db.query(PersonInNeed).filter(PersonInNeed.id == person_id).first()
    if not person:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"PersonInNeed with id={person_id} not found",
        )
    return person
