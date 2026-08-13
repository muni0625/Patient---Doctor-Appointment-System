from sqlalchemy import Column, Integer, String, DateTime, func
from app.database import Base

class Department(Base):
    __tablename__ = 'departments'
    id = Column(Integer, primary_key = True, index = True)
    name = Column(String(100), nullable = False)
    description = Column(String)
    created_on = Column(DateTime(timezone = True), server_default = func.now())
