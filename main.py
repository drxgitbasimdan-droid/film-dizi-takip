"""FastAPI Film Dizi Takip uygulaması giriş noktası"""
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from config import validate_settings
from database import init_db
from api.routes import router as api_router

BASE_DIR = Path(__file__).resolve().parent


@asynccontextmanager
async def lifespan(app: FastAPI):
    issues = validate_settings()
    if issues:
        print("UYARI:", "; ".join(issues))
    await init_db()
    yield


app = FastAPI(title="Film Dizi Takip", description="M3U ve TMDb ile dizi takibi", lifespan=lifespan)

if (BASE_DIR / "static").exists():
    app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
app.include_router(api_router, prefix="/api", tags=["api"])


@app.get("/")
async def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})


@app.get("/missing")
async def missing_page(request: Request):
    return templates.TemplateResponse("missing.html", {"request": request})


@app.get("/calendar")
async def calendar_page(request: Request):
    return templates.TemplateResponse("calendar.html", {"request": request})


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
