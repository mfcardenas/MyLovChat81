from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .. import models, schemas
from ..database import get_session

router = APIRouter(prefix="/profiles", tags=["profiles"])


def get_db():
    with get_session() as session:
        yield session


def _get_profile_or_404(session: Session, profile_id: int) -> models.Profile:
    profile = session.get(models.Profile, profile_id)
    if not profile:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Profile not found")
    return profile


@router.post("", response_model=schemas.ProfileRead, status_code=status.HTTP_201_CREATED)
def create_profile(payload: schemas.ProfileCreate, session: Session = Depends(get_db)):
    profile = models.Profile(
        name=payload.name,
        model=payload.model,
        system_prompt=payload.system_prompt,
        parameters=payload.parameters,
    )
    session.add(profile)
    try:
        session.commit()
    except IntegrityError as exc:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Profile name already exists") from exc
    except Exception:
        session.rollback()
        raise
    session.refresh(profile)
    return profile


@router.get("", response_model=list[schemas.ProfileRead])
def list_profiles(session: Session = Depends(get_db)):
    return session.query(models.Profile).order_by(models.Profile.id).all()


@router.get("/{profile_id}", response_model=schemas.ProfileRead)
def get_profile(profile_id: int, session: Session = Depends(get_db)):
    return _get_profile_or_404(session, profile_id)


@router.put("/{profile_id}", response_model=schemas.ProfileRead)
def update_profile(profile_id: int, payload: schemas.ProfileUpdate, session: Session = Depends(get_db)):
    profile = _get_profile_or_404(session, profile_id)

    for field, value in payload.dict(exclude_unset=True).items():
        setattr(profile, field, value)

    try:
        session.commit()
    except IntegrityError as exc:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Profile name already exists") from exc
    except Exception:
        session.rollback()
        raise
    session.refresh(profile)
    return profile


@router.delete("/{profile_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_profile(profile_id: int, session: Session = Depends(get_db)):
    profile = _get_profile_or_404(session, profile_id)
    session.delete(profile)
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise
    return None
