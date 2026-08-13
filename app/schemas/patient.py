from datetime import date, datetime
from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional

class PatientRequestBody(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    dob: date
    gender: str
    address: Optional[str] = None

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        value = value.strip()
        if len(value) < 2:
            raise ValueError("Name must contain at least 2 characters")
        return value

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value):
        value = value.strip()
        if not value.isdigit():
            raise ValueError("Phone Number must contain digits.")
        if 10 < len(value) or len(value) > 15:
            raise ValueError("Phone Number must contain 10 - 15 digits")
        return value

    @field_validator("dob")
    @classmethod
    def validate_dob(cls, value):
        if value > date.today():
            raise ValueError("Date of Birth cannot be in the future")
        return value

    @field_validator("gender")
    @classmethod
    def validate_gender(cls, value):
        allowed_gender = ["Male", "Female", "Other"]
        if value not in allowed_gender:
            raise ValueError("Gender must be Male, Female, Other")
        return value

class PatientUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    dob: str | None = None
    gender: str | None = None
    address: str | None = None

class PatientResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    dob: date
    gender: str
    address: Optional[str] = None