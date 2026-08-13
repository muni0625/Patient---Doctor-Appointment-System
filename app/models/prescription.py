from datetime import timezone
from sqlalchemy import Column, Integer, Date, Time, Text, ForeignKey, func
from app.database import Base

class Prescription(Base):
    __tablename__ = "prescription"
    id = Column(Integer, primary_key = True, index = True)
    appointment_id = Column(Integer, ForeignKey("appointments.id", ondelete = "CASCADE"), unique = True, nullable = False)
    medicines = Column(Text, nullable = False)
    dosage_notes = Column(Text, nullable = True)
    issued_on = Column(Date, nullable = False, server_default = func.current_date())