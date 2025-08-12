from typing import Optional, Dict
from datetime import datetime, date
from sqlmodel import SQLModel, Field, Column, JSON

class WeatherRequest(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    raw_location: str
    normalized_name: str
    latitude: float
    longitude: float
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    # store Open-Meteo response (current/forecast or archive) as JSON
    weather_payload: Optional[Dict] = Field(default=None, sa_column=Column(JSON))
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
