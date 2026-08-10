from fastapi import FastAPI,Depends,HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import null
from database import SessionLocal
from models import stationTypes,stations

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
class stationTypesCreate(BaseModel):
    name:str

class stationsCreate(BaseModel):
    station_code:str
    type_id:int
    price_per_kwh:float
    status:str
 
@app.get("/station_types") 
def get_station_types(db: Session = Depends(get_db)):
    station_types = db.query(stationTypes).all()
    return {
        'message': 'Lấy danh sách thành công',
        'data': station_types
    }
@app.post("/station_types")
def add_station_type(station_type: stationTypesCreate, db: Session = Depends(get_db)):
    new_station_type = stationTypes(name=station_type.name)

    db.add(new_station_type)
    db.commit()
    db.refresh(new_station_type)
    return {
        'message': 'Tạo loại trạm sạc thành công',
        'data': new_station_type
    }
@app.delete("/station_types/{station_type_id}")
def delete_station_type(station_type_id: int, db: Session = Depends(get_db)):
    db_station_type = db.query(stationTypes).filter(stationTypes.id == station_type_id).first()
    if not db_station_type:
        raise HTTPException(status_code=404, detail="Station type not found")
    db.delete(db_station_type)
    db.commit()
    return {
        'message': 'Station type deleted successfully'
    }