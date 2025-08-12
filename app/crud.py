from typing import List, Optional
from datetime import datetime
from sqlmodel import Session, select
from .models import WeatherRequest

def create_request(session: Session, obj: WeatherRequest) -> WeatherRequest:
    session.add(obj)
    session.commit()
    session.refresh(obj)
    return obj

def list_requests(session: Session) -> List[WeatherRequest]:
    return session.exec(select(WeatherRequest).order_by(WeatherRequest.id.desc())).all()

def get_request(session: Session, req_id: int) -> Optional[WeatherRequest]:
    return session.get(WeatherRequest, req_id)

def update_request(session: Session, req: WeatherRequest, *, payload: dict) -> WeatherRequest:
    for k, v in payload.items():
        setattr(req, k, v)
    req.updated_at = datetime.utcnow()
    session.add(req)
    session.commit()
    session.refresh(req)
    return req

def delete_request(session: Session, req: WeatherRequest) -> None:
    session.delete(req)
    session.commit()
