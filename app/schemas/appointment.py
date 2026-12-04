from typing import Literal
from pydantic import BaseModel, field_validator
from datetime import date, time, datetime

class AppointmentsRequestBody(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    appointment_date: date
    appointment_time: time
    status: Literal["scheduled", "completed", "cancelled", "no show"] = "scheduled"
    reason: str | None = None

class AppointmentCreate(AppointmentsRequestBody):
    @field_validator("appointment_date")
    @classmethod
    def validate_appointment_date(cls, value):
        if value < date.today():
            raise ValueError("Appointment date cannot be in the past")
        return value
    
class AppointmentsResponse(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    appointment_date: date
    appointment_time: time
    status: str
    reason: str | None = None
    created_at: datetime

