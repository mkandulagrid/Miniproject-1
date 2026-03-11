from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.database import engine, Base
from app.routers import urls, stats, dashboard
from app.scheduler import create_scheduler
from app.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    scheduler = create_scheduler()
    scheduler.start()
    print(f"[Sentinel] Scheduler started. Checking every {settings.CHECK_INTERVAL_SECONDS}s.")
    yield
    scheduler.shutdown()
    print("[Sentinel] Scheduler stopped.")


app = FastAPI(title=settings.PROJECT_NAME, lifespan=lifespan)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
app.state.templates = templates

app.include_router(urls.router)
app.include_router(stats.router)
app.include_router(dashboard.router)
