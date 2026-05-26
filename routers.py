from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import Trip, get_db
from schemas import TripCreate, TripRead

router = APIRouter(prefix="/trips", tags=["Trips"])


@router.post("", response_model=TripRead, status_code=201)
def create_trip(body: TripCreate, db: Session = Depends(get_db)):
    trip = Trip(
        title=body.title,
        location=body.location,
        date=body.date,
        notes=body.notes,
        tags=",".join(body.tags) if body.tags else None,
    )
    db.add(trip)
    db.commit()
    db.refresh(trip)
    return trip


@router.get("", response_model=list[TripRead])
def list_trips(db: Session = Depends(get_db)):
    return db.query(Trip).order_by(Trip.date).all()


@router.get("/{trip_id}", response_model=TripRead)
def get_trip(trip_id: int, db: Session = Depends(get_db)):
    trip = db.query(Trip).filter(Trip.id == trip_id).first()
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")
    return trip


@router.delete("/{trip_id}", status_code=204)
def delete_trip(trip_id: int, db: Session = Depends(get_db)):
    trip = db.query(Trip).filter(Trip.id == trip_id).first()
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")
    db.delete(trip)
    db.commit()
