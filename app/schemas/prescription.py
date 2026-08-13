from pydantic import BaseModel, field_validator
from datetime import date

class PrescriptionRequestBody(BaseModel):
    id: int
    appointment_id: int
    medicines: str
    dosage_notes: str | None = None

    @field_validator("medicines")
    @classmethod
    def validate_medicines(cls, value):
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Medicines must contain at least 3 characters.")
        return value

    @field_validator("dosage_notes")
    @classmethod
    def validate_dosage_notes(cls, value):
        if value is not None:
            value = value.strip()
            if len(value) < 4:
                raise ValueError("Dosage Notes must contain at least 4 characters.")
        return value
    
class PrescriptionResponce(BaseModel):
    id: int
    appointment_id: int
    medicines: str
    dosage_notes: str | None = None
    issued_on: date

    class Config:
        from_attributes = True

class PrescriptionUpdate(BaseModel):
    appointment_id: int | None = None
    medicines: str | None = None
    dosage_notes: str | None = None

    @field_validator("medicines")
    @classmethod
    def validate_medicines(cls, value):
        if value is None:
            return value
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Medicines must contain at least 3 characters.")
        return value

    @field_validator("dosage_notes")
    @classmethod
    def validate_dosage_notes(cls, value):
        if value is not None:
            value = value.strip()
            if len(value) < 4:
                raise ValueError("Dosage Notes must contain at least 4 characters.")
        return value