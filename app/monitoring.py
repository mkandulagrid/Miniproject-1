import time
from collections import defaultdict

import httpx
from sqlalchemy.orm import Session

from app import models, crud
from app.config import settings
from app.email_utils import send_alert_email

_consecutive_failures: dict[int, int] = defaultdict(int)


def check_single_url(db: Session, url: models.MonitoredURL) -> None:
    start = time.perf_counter()
    status_code: int | None = None
    response_time_ms: float | None = None
    is_up = False
    error_message: str | None = None

    try:
        with httpx.Client(timeout=settings.HTTP_TIMEOUT_SECONDS, follow_redirects=True) as client:
            resp = client.get(url.url)
            status_code = resp.status_code
            response_time_ms = round((time.perf_counter() - start) * 1000, 2)
            is_up = 200 <= resp.status_code < 400
            if not is_up:
                error_message = f"HTTP {resp.status_code}"
    except httpx.TimeoutException:
        response_time_ms = round((time.perf_counter() - start) * 1000, 2)
        error_message = "Request timed out"
    except Exception as exc:
        response_time_ms = round((time.perf_counter() - start) * 1000, 2)
        error_message = str(exc)

    crud.create_check(
        db,
        url=url,
        status_code=status_code,
        response_time_ms=response_time_ms,
        is_up=is_up,
        error_message=error_message,
    )

    if is_up:
        _consecutive_failures[url.id] = 0
    else:
        _consecutive_failures[url.id] += 1
        if _consecutive_failures[url.id] >= settings.ALERT_CONSECUTIVE_FAILURES:
            send_alert_email(url.email, url.url, error_message or "Unknown error")
            _consecutive_failures[url.id] = 0


def run_all_checks(db: Session) -> None:
    urls = crud.get_urls(db)
    for u in urls:
        if u.is_active:
            check_single_url(db, u)
