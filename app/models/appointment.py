from datetime import timezone
from sqlalchemy import Column, Integer, String, Date, Time, DateTime, Text, ForeignKey, UniqueConstraint, CheckConstraint, func
from app.database import Base

class Appointment(Base):
    __tablename__ = "appointments"
    id = Column(Integer, primary_key = True, index = True)
    patient_id = Column(Integer, ForeignKey("patients.id", ondelete = "CASCADE"), nullable = False)
    doctor_id = Column(Integer, ForeignKey("doctors.id", ondelete = "RESTRICT"), nullable = False)
    appointment_date = Column(Date, nullable = False)
    appointment_time = Column(Time, nullable = False)
    status = Column(String(20), nullable = False, server_default = "scheduled")
    reason = Column(Text, nullable = True)
    created_at = Column(DateTime(timezone = True), nullable = False, server_default = func.now())

    __table_agrs__ = (
        CheckConstraint(
            "status IN ('scheduled', 'completed', 'cancelled', 'no_show')", name = "chk_appointment_status"
        ),

        UniqueConstraint(
            "doctor_id", "appointment_date", "appointment_time", name = "uq_doctor_datetime"
        ),
    )