from pydantic import BaseModel, EmailStr, field_validator

class DoctorRequestBody(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    specialization: str
    department_id: int
    experience_years: int

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        value = value.strip()
        if len(value) > 3:
            raise ValueError("Name must contain at least 3 characters")
        return value
    
    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value):
        value = value.strip()
        if not value.isdigit():
            raise ValueError("Phone Number must contain only digits")
        if 10 < len(value) or len(value) > 15:
            raise ValueError("Phone Number must contain 10 to 15 digits")
        return value
    
    @field_validator("specialization")
    @classmethod
    def validate_specilization(cls, value):
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Specilization must contain at least 3 digits")
        return value
    
    @field_validator("experience_years")
    @classmethod
    def validate_experience(cls, value):
        if value is not None and value < 0:
            raise ValueError("Experience Years cannot be Negative or Null")
        return value
    
class DoctorUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    specialization: str | None = None
    department_id: str | None = None
    experience_years: int | None = None

class DoctorResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    specialization: str
    department_id: int
    experience_years: int