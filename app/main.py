from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlmodel import SQLModel
from .database import engine
from .routers import weather_requests, export

app = FastAPI(title="Weather App – PM Accelerator")

templates = Jinja2Templates(directory="app/templates")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/info")
def info(request: Request):
    return templates.TemplateResponse("base.html", {
        "request": request,
        "page_title": "About",
        "about_html": (
            "<h2>Built by: <strong>Jibin Kunjumon</strong></h2>"
            "<p>This demo is for the PM Accelerator Software Engineer Bootcamp – AI/ML Application. "
            "See the <a href='https://www.linkedin.com/company/product-manager-accelerator/'>PM Accelerator LinkedIn</a>.</p>"
        ),
    })

app.include_router(weather_requests.router, prefix="/api/requests", tags=["requests"])
app.include_router(export.router, prefix="/export", tags=["export"])
