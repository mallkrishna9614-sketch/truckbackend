from sqlalchemy import Column, Integer, String, Float
from database import Base

class Driver(Base):
    __tablename__ = "drivers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    city = Column(String)
    truck_number = Column(String)
    min_rate = Column(Float)
    trust_score = Column(Float, default=100)


class Load(Base):
    __tablename__ = "loads"

    id = Column(Integer, primary_key=True, index=True)
    pickup = Column(String)
    destination = Column(String)
    weight = Column(Float)
    budget = Column(Float)
    status = Column(String, default="AVAILABLE")

class Contract(Base):
    __tablename__ = "contracts"

    id = Column(Integer, primary_key=True, index=True)
    driver_id = Column(Integer)
    load_id = Column(Integer)
    final_rate = Column(Float)
    status = Column(String, default="ACTIVE")