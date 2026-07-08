from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from schema import ParkingSlotCreate
from user_service import create_parking_slot, get_all_parking_slots, get_parking_slot_by_id

app = FastAPI()

Base.metadata.create_all(bind = engine)

@app.post("/parking-slots")
def add_parking_slot(
    parking_slot: ParkingSlotCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    return create_parking_slot(
        parking_slot = parking_slot,
        db = db,
        path = request.url.path
    )

@app.get("/parking-slots")
def get_parking_slots(
    request: Request,
    db: Session = Depends(get_db)
):
    return get_all_parking_slots(
        db = db,
        path = request.url.path
    )

@app.get("/parking-slots/{slot_id}")
def get_parking_slot(
    slot_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    return get_parking_slot_by_id(
        slot_id = slot_id,
        db = db,
        path = request.url.path
    )