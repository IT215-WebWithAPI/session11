from fastapi import FastAPI, HTTPException, Depends, Request
from database import get_db, Base, engine
from sqlalchemy.orm import Session
from sqlalchemy import text
from model import ParkingRequestDTO, ParkingModel
from parking_services import create_parking, get_all
from datetime import datetime, timezone

app = FastAPI(
    title="session11"
)

Base.metadata.create_all(engine)

@app.get("/connection-test")
def test_connection(db: Session = Depends(get_db)):
    try: 
        db.execute(text("SELECT 1"))
        return {
            "Kết nối thành công!"
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Không thể kết nối tới database {str(e)}")

@app.post("/parking_slots")
def add_slot(student: ParkingRequestDTO, req: Request, db: Session = Depends(get_db)):
    result = create_parking(db, student, req)
    return result

@app.get("/parking-slots")
def get_all_parking_slot(req: Request, db: Session = Depends(get_db)):
    result = get_all(db)

    return {
        "status_code": 200,
        "message": "lấy thành công!",
        "error": None,
        "data": result,
        "path": str(req.url.path),
        "timestamp": str(datetime.now(timezone.utc).isoformat())
    }