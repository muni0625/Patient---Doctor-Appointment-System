from sqlalchemy import Column, Integer, String, Date, DateTime, func
from app.database import Base

class Patient(Base):
    __tablename__ = 'patients'
    id = Column(Integer, primary_key = True, index = True)
    name = Column(String(100), nullable = False)
    email = Column(String(120), unique = True, index = True, nullable = False)
    phone = Column(String(15), unique = True, nullable = False)
    dob = Column(Date, nullable = True)
    gender = Column(String(15), nullable = False)
    address = Column(String(255), nullable = True)
    registered_on = Column(DateTime(timezone = True), server_default = func.now())
