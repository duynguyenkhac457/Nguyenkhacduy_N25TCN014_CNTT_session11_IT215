from datetime import datetime

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from fastapi import Request

from sqlalchemy.orm import Session

from database import get_db
from models import ParkingSlot
from schemas import ParkingSlotCreate

router = APIRouter()

@router.post("/parking-slots", status_code=201)
def create_slot(
        slot: ParkingSlotCreate,
        request: Request,
        db: Session = Depends(get_db)
):

    try:

        parking = ParkingSlot(
            slot_code=slot.slot_code,
            zone_name=slot.zone_name,
            max_weight=slot.max_weight,
            is_available=slot.is_available
        )

        db.add(parking)
        db.commit()
        db.refresh(parking)

        return {
            "statusCode": 201,
            "message": "Thêm vị trí đỗ xe thành công",
            "error": None,
            "data": parking,
            "path": str(request.url.path),
            "timestamp": datetime.utcnow()
        }

    except Exception:

        db.rollback()

        raise HTTPException(
            status_code=400,
            detail="Slot code already exists"
        )
        
@router.get("/parking-slots")
def get_all_slots(
        request: Request,
        db: Session = Depends(get_db)
):

    slots = db.query(ParkingSlot).all()

    return {
        "statusCode": 200,
        "message": "Lấy danh sách thành công",
        "error": None,
        "data": slots,
        "path": str(request.url.path),
        "timestamp": datetime.utcnow()
    }
    
    
@router.get("/parking-slots/{slot_id}")
def get_slot(
        slot_id: int,
        request: Request,
        db: Session = Depends(get_db)
):

    slot = db.query(ParkingSlot).filter(
        ParkingSlot.id == slot_id
    ).first()

    if not slot:

        raise HTTPException(
            status_code=404,
            detail="Parking slot not found"
        )

    return {
        "statusCode": 200,
        "message": "Lấy thông tin thành công",
        "error": None,
        "data": slot,
        "path": str(request.url.path),
        "timestamp": datetime.utcnow()
    }
    
