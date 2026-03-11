from fastapi import APIRouter, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi import status as http_status
from sqlalchemy.orm import Session

from app.deps import get_db_session
from app import crud, schemas

router = APIRouter(tags=["Dashboard"])


@router.get("/", response_class=HTMLResponse)
def index(request: Request, db: Session = Depends(get_db_session)):
    urls = crud.get_urls(db)
    return request.app.state.templates.TemplateResponse(
        "index.html", {"request": request, "urls": urls}
    )


@router.post("/register", response_class=RedirectResponse)
def register_url_form(
    url: str = Form(...),
    email: str = Form(...),
    db: Session = Depends(get_db_session),
):
    data = schemas.URLCreate(url=url, email=email)
    crud.create_url(db, data)
    return RedirectResponse(url="/", status_code=http_status.HTTP_303_SEE_OTHER)


@router.get("/detail/{url_id}", response_class=HTMLResponse)
def detail_page(url_id: int, request: Request, db: Session = Depends(get_db_session)):
    obj = crud.get_url(db, url_id)
    if not obj:
        return RedirectResponse(url="/", status_code=http_status.HTTP_302_FOUND)
    uptime = crud.calculate_uptime_last_24h(db, url_id)
    return request.app.state.templates.TemplateResponse(
        "detail.html", {"request": request, "url": obj, "uptime": uptime}
    )
