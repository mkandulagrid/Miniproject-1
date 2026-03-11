from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, schemas
from app.deps import get_db_session

router = APIRouter(prefix="/stats", tags=["Stats"])


@router.get("/uptime/{url_id}", response_model=schemas.UptimeStats)
def uptime_last_24h(url_id: int, db: Session = Depends(get_db_session)):
    obj = crud.get_url(db, url_id)
    if not obj:
        raise HTTPException(status_code=404, detail="URL not found")
    return crud.calculate_uptime_last_24h(db, url_id)


@router.get("/history/{url_id}")
def history_for_chart(url_id: int, db: Session = Depends(get_db_session)):
    obj = crud.get_url(db, url_id)
    if not obj:
        raise HTTPException(status_code=404, detail="URL not found")
    checks = crud.get_checks_for_url(db, url_id, limit=500)
    return {
        "url": obj.url,
        "data": [
            {
                "timestamp": c.timestamp.isoformat(),
                "is_up": c.is_up,
                "status_code": c.status_code,
                "response_time_ms": c.response_time_ms,
                "error_message": c.error_message,
            }
            for c in reversed(checks)
        ],
    }
