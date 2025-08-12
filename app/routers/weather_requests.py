from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlmodel import Session
from datetime import date as _date
from httpx import HTTPStatusError

from ..database import get_session
from .. import crud
from ..models import WeatherRequest
from ..schemas import RequestCreate, RequestUpdate
from ..services.geocode import geocode_query
from ..services.weather import current_and_5day, archive_range

router = APIRouter()

@router.get("/", response_model=list[dict])
def list_all(session: Session = Depends(get_session)):
    items = crud.list_requests(session)
    raw = [(i.dict() if hasattr(i, "dict") else i.model_dump()) for i in items]
    return jsonable_encoder(raw)

@router.post("/")
async def create(data: RequestCreate, session: Session = Depends(get_session)):
    # figure out coordinates
    if data.latitude is not None and data.longitude is not None:
        lat, lon = data.latitude, data.longitude
        normalized_name = f"{lat:.4f},{lon:.4f}"
        raw_location = data.location or normalized_name
    elif data.location:
        g = await geocode_query(data.location)
        if not g:
            raise HTTPException(status_code=400, detail="Location not found. Try a more specific name.")
        lat, lon = g["lat"], g["lon"]
        normalized_name = g["name"]
        raw_location = data.location
    else:
        raise HTTPException(status_code=400, detail="Provide either 'location' or 'latitude'+'longitude'.")

    # choose archive vs forecast
    today = _date.today()
    try:
        if data.start_date and data.end_date:
            if data.start_date > data.end_date:
                raise HTTPException(status_code=400, detail="start_date must be <= end_date")

            if data.end_date <= today:
                payload = await archive_range(lat, lon, data.start_date, data.end_date)
            else:
                # touches the future → use forecast instead of crashing
                payload = await current_and_5day(lat, lon)
        else:
            payload = await current_and_5day(lat, lon)
    except HTTPStatusError as e:
        # surface a clear 400 with the upstream message
        raise HTTPException(status_code=400, detail=f"Upstream weather API error: {e.response.status_code} {e.response.reason_phrase}")

    obj = WeatherRequest(
        raw_location=raw_location,
        normalized_name=normalized_name,
        latitude=lat,
        longitude=lon,
        start_date=data.start_date,
        end_date=data.end_date,
        weather_payload=payload,
    )
    obj = crud.create_request(session, obj)
    return obj

@router.get("/{req_id}")
def get_one(req_id: int, session: Session = Depends(get_session)):
    obj = crud.get_request(session, req_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Not found")
    return obj

@router.put("/{req_id}")
async def update(req_id: int, data: RequestUpdate, session: Session = Depends(get_session)):
    obj = crud.get_request(session, req_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Not found")

    # resolve coordinates (location or lat/lon may be updated)
    lat, lon = obj.latitude, obj.longitude
    normalized_name = obj.normalized_name
    raw_location = obj.raw_location

    if data.latitude is not None and data.longitude is not None:
        lat, lon = data.latitude, data.longitude
        normalized_name = f"{lat:.4f},{lon:.4f}"
        raw_location = data.location or normalized_name
    elif data.location:
        g = await geocode_query(data.location)
        if not g:
            raise HTTPException(status_code=400, detail="Location not found.")
        lat, lon = g["lat"], g["lon"]
        normalized_name = g["name"]
        raw_location = data.location

    start = data.start_date if data.start_date is not None else obj.start_date
    end = data.end_date if data.end_date is not None else obj.end_date

    if start and end and start > end:
        raise HTTPException(status_code=400, detail="start_date must be <= end_date")

    today = _date.today()
    try:
        if start and end:
            if end <= today:
                payload = await archive_range(lat, lon, start, end)
            else:
                payload = await current_and_5day(lat, lon)
        else:
            payload = await current_and_5day(lat, lon)
    except HTTPStatusError as e:
        raise HTTPException(status_code=400, detail=f"Upstream weather API error: {e.response.status_code} {e.response.reason_phrase}")

    updated = {
        "raw_location": raw_location,
        "normalized_name": normalized_name,
        "latitude": lat,
        "longitude": lon,
        "start_date": start,
        "end_date": end,
        "weather_payload": payload,
    }
    return crud.update_request(session, obj, payload=updated)

@router.delete("/{req_id}")
def delete(req_id: int, session: Session = Depends(get_session)):
    obj = crud.get_request(session, req_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Not found")
    crud.delete_request(session, obj)
    return {"ok": True}
