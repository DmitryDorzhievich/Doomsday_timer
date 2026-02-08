from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import date

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

release_date = date(2026, 12, 18)

@app.get("/countdown", response_class=HTMLResponse)
def countdown(request: Request):
    today = date.today()
    days_left = (release_date - today).days

    return templates.TemplateResponse(
        "countdown.html",
        {
            "request": request,
            "days_left": days_left,
            "release_date": release_date.isoformat(),
        }
    )
