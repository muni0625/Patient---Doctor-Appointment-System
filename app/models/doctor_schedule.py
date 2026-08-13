from sqlalchemy import Column, Integer, String, Time, ForeignKey, UniqueConstraint, CheckConstraint
from app.database import Base

class DoctorSchedule(Base):
    __tablename__ = "doctor_schedules"
    id = Column(Integer, primary_key = True, index = True)
    doctor_id = Column(Integer, ForeignKey("doctors.id", ondelete = "CASCADE"), nullable = False)
    day_of_week = Column(String(20), nullable = False)
    start_time = Column(Time, nullable = False)
    end_time = Column(Time, nullable = False)

    __table_args__ = (
        CheckConstraint(
            "day_of_week IN ('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')",
            name = "chk_day_of_week"
        ),
        CheckConstraint(
            end_time > start_time, name = "chk_time"
        ),
        UniqueConstraint(
            "doctor_id", "day_of_week", "start_time", name = "uq_doctor_day_slot"
        ),
    )