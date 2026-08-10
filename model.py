from database import Base
from sqlalchemy import Column,Integer,String,Float

class StationTypes(Base):
    __tablename__='station_types'
    id = Column(Integer,primary_key=True,index=True)
    name = Column(String(255),nullable=False)
class stations(Base):
    __tablename__='stations'
    id = Column(Integer,primary_key=True,index=True)
    station_code = Column(String(255),nullable=False)
    type_id = Column(Integer,nullable=False)
    price_per_kwh = Column(Float,nullable=False)
    status = Column(String(255),nullable=False)