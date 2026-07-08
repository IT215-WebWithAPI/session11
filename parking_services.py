from sqlalchemy.orm import Session
from model import ParkingRequestDTO, ParkingModel
from fastapi import HTTPException, Request
from datetime import datetime, timezone

def create_parking(db: Session, parking: ParkingRequestDTO, req: Request):
    try: 
        new_parking = ParkingModel(
            slot_code = parking.slot_code,
            zone_name = parking.zone_name,
            max_weight = parking.max_weight,
            is_available = parking.is_available
        )

        db.add(new_parking)
        db.commit()
        db.refresh(new_parking)
        return {
            "status_code": 201,
            "message": "Thêm thành công!",
            "error": None,
            "data": {
                "id": new_parking.id,
                "slot_code": new_parking.slot_code,
                "zone_name": new_parking.zone_name,
                "max_weight": new_parking.max_weight,
                "is_available": new_parking.is_available
            },
            "path": str(req.url.path),
            "timestamp": str(datetime.now(timezone.utc).isoformat())
        }

    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Không thể thêm dữ liệu {str(e)}")
    
def get_all(db: Session):
    return db.query(ParkingModel).all()


def get_parking_by_id(db: Session, parking_id: int):
    return db.query(ParkingModel).filter(ParkingModel.id == parking_id).first()