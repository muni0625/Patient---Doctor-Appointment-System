from datetime import time
from pydantic import BaseModel, field_validator, model_validator

class DoctScheduleRequestBody(BaseModel):
    id: int
    doctor_id: int
    day_of_week: str
    start_time: time
    end_time: time

    @field_validator("day_of_week")
    @classmethod
    def validate_day(cls, value):
        allowed_days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        if value not in allowed_days:
            raise ValueError("Day must be Monday, Tuesday, Wednesday, Thursday, Friday, Saturday or Sunday")
        return value
    
    @model_validator(mode = "after")
    def validate_time(self):
        if self.end_time <= self.start_time:
            raise ValueError("End time must be greater than Start time")
        return self

class DoctScheduleUpdate(BaseModel):
    doctor_id: int | None = None
    day_of_week: str | None = None
    start_time: time | None = None
    end_time: time | None = None

    @field_validator("day_of_week")
    @classmethod
    def validate_day(cls, value):
        if value is None:
            return value
        allowed_days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        if value not in allowed_days:
            raise ValueError("Invalid day of week")
        return value
    
    @model_validator(mode = "after")
    def validate_time(self):
        if (self.start_time is not None and self.end_time is not None and self.end_time <= self.start_time):
            raise ValueError("End time must be greater than start time")
        return self

class DoctScheduleResponse(BaseModel):
    id: int
    doctor_id: int
    day_of_week: str
    start_time: time
    end_time: time