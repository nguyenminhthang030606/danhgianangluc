from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
DATABASE_URL = ('mysql+pymysql://username:password@localhost/ev_charging_db')
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind= engine
)

class Base(DeclarativeBase):
    pass