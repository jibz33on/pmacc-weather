from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse, PlainTextResponse
from fastapi.encoders import jsonable_encoder
from sqlmodel import Session
from io import StringIO
from ..database import get_session
from .. import crud

router = APIRouter()

@router.get(".json")
def export_json(session: Session = Depends(get_session)):
    items = crud.list_requests(session)
    # Convert SQLModel objects to dictionaries (works with both Pydantic v1 and v2)
    rows = []
    for i in items:
        if hasattr(i, "model_dump"):  # Pydantic v2
            rows.append(i.model_dump())
        else:  # Pydantic v1
            rows.append(i.dict())
    return JSONResponse(content=jsonable_encoder(rows))

@router.get(".csv")
def export_csv(session: Session = Depends(get_session)):
    items = crud.list_requests(session)
    out = StringIO()
    out.write("id,normalized_name,latitude,longitude,start_date,end_date\n")
    for i in items:
        out.write(f"{i.id},{i.normalized_name},{i.latitude},{i.longitude},{i.start_date},{i.end_date}\n")
    return PlainTextResponse(out.getvalue(), media_type="text/csv")

@router.get(".md")
def export_md(session: Session = Depends(get_session)):
    items = crud.list_requests(session)
    out = StringIO()
    out.write("# Weather Requests\n\n")
    out.write("| ID | Name | Lat | Lon | Start | End |\n|---:|---|---:|---:|---|---|\n")
    for i in items:
        out.write(f"| {i.id} | {i.normalized_name} | {i.latitude:.4f} | {i.longitude:.4f} | {i.start_date} | {i.end_date} |\n")
    return PlainTextResponse(out.getvalue(), media_type="text/markdown")
