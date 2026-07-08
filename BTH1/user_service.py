from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from datetime import datetime, UTC
from models import ParkingSlotModel
from schema import ParkingSlotCreate

def create_parking_slot(
    parking_slot: ParkingSlotCreate,
    db: Session,
    path: str
):
    if db.query(ParkingSlotModel).filter(ParkingSlotModel.slot_code == parking_slot.slot_code).first():
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = "Slot code already exists"
        )
    try:
        new_slot = ParkingSlotModel(
            slot_code = parking_slot.slot_code,
            zone_name = parking_slot.zone_name,
            max_weight = parking_slot.max_weight
        )
        db.add(new_slot)
        db.commit()
        db.refresh(new_slot)
        return {
            "statusCode": status.HTTP_201_CREATED,
            "message": "Thêm vị trí đỗ xe thành công",
            "error": None,
            "data": new_slot,
            "path": path,
            "timestamp": datetime.now(UTC).isoformat()
        }
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail = "Database error"
        )

def get_all_parking_slots(
    db: Session,
    path: str
):
    slots = db.query(ParkingSlotModel).all()
    return {
        "statusCode": status.HTTP_200_OK,
        "message": "Lấy danh sách vị trí đỗ xe thành công",
        "error": None,
        "data": slots,
        "path": path,
        "timestamp": datetime.now(UTC).isoformat()
    }

def get_parking_slot_by_id(
    slot_id: int,
    db: Session,
    path: str
):
    slot = db.query(ParkingSlotModel).filter(ParkingSlotModel.id == slot_id).first()
    if not slot:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Parking slot not found"
        )
    return {
        "statusCode": status.HTTP_200_OK,
        "message": "Lấy thông tin vị trí đỗ xe thành công",
        "error": None,
        "data": slot,
        "path": path,
        "timestamp": datetime.now(UTC).isoformat()
    }