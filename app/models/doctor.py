from sqlalchemy import Column, Integer, String, CheckConstraint
from app.database import Base

class Doctor(Base):
    __tablename__ = "doctors"
    id = Column(Integer, primary_key = True, index = True)
    name = Column(String(100), nullable = False)
    email = Column(String(100), unique = True, nullable = False)
    phone = Column(String(15), nullable = False)
    specialization = Column(String(100), nullable = False)
    department_id = Column(Integer, nullable = False)
    experience_years = Column(Integer, nullable = False)

    __table_args__ = (
        CheckConstraint("experience_years >= 0", name = "chk_experience_years"),
    )

