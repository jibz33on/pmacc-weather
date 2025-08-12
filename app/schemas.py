from typing import Optional
from datetime import date
from pydantic import BaseModel, field_validator

class RequestCreate(BaseModel):
    location: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None

    @field_validator("end_date")
    @classmethod
    def validate_dates(cls, v, info):
        # If start provided but end missing or vice versa, that's okay; we'll fetch current/forecast
        return v
class RequestUpdate(BaseModel):
    location: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
