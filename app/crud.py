import datetime as dt
from sqlalchemy import func
from sqlalchemy.orm import Session
from app import models, schemas


def create_url(db: Session, data: schemas.URLCreate) -> models.MonitoredURL:
    obj = models.MonitoredURL(url=str(data.url), email=data.email)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def get_urls(db: Session) -> list[models.MonitoredURL]:
    return db.query(models.MonitoredURL).all()


def get_url(db: Session, url_id: int) -> models.MonitoredURL | None:
    return db.query(models.MonitoredURL).filter(models.MonitoredURL.id == url_id).first()


def update_url(db: Session, url_id: int, data: schemas.URLUpdate) -> models.MonitoredURL | None:
    obj = get_url(db, url_id)
    if not obj:
        return None
    if data.is_active is not None:
        obj.is_active = data.is_active
    if data.email is not None:
        obj.email = data.email
    db.commit()
    db.refresh(obj)
    return obj


def delete_url(db: Session, url_id: int) -> bool:
    obj = get_url(db, url_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True


def create_check(
    db: Session,
    url: models.MonitoredURL,
    *,
    status_code: int | None,
    response_time_ms: float | None,
    is_up: bool,
    error_message: str | None = None,
) -> models.URLCheck:
    check = models.URLCheck(
        url_id=url.id,
        status_code=status_code,
        response_time_ms=response_time_ms,
        is_up=is_up,
        error_message=error_message,
    )
    db.add(check)
    db.commit()
    db.refresh(check)
    return check


def get_checks_for_url(db: Session, url_id: int, limit: int = 200) -> list[models.URLCheck]:
    return (
        db.query(models.URLCheck)
        .filter(models.URLCheck.url_id == url_id)
        .order_by(models.URLCheck.timestamp.desc())
        .limit(limit)
        .all()
    )


def calculate_uptime_last_24h(db: Session, url_id: int) -> schemas.UptimeStats:
    since = dt.datetime.utcnow() - dt.timedelta(hours=24)
    total = (
        db.query(func.count(models.URLCheck.id))
        .filter(models.URLCheck.url_id == url_id, models.URLCheck.timestamp >= since)
        .scalar() or 0
    )
    success = (
        db.query(func.count(models.URLCheck.id))
        .filter(
            models.URLCheck.url_id == url_id,
            models.URLCheck.timestamp >= since,
            models.URLCheck.is_up == True,
        )
        .scalar() or 0
    )
    uptime = round((success / total * 100), 2) if total > 0 else 0.0
    return schemas.UptimeStats(
        url_id=url_id,
        uptime_percentage=uptime,
        total_checks=total,
        successful_checks=success,
    )