from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger

from app.database import SessionLocal
from app.monitoring import run_all_checks
from app.config import settings


def _check_job() -> None:
    db = SessionLocal()
    try:
        run_all_checks(db)
    finally:
        db.close()


def create_scheduler() -> BackgroundScheduler:
    scheduler = BackgroundScheduler(timezone="UTC")
    scheduler.add_job(
        _check_job,
        IntervalTrigger(seconds=settings.CHECK_INTERVAL_SECONDS),
        id="sentinel_checks",
        replace_existing=True,
        misfire_grace_time=30,
    )
    return scheduler
