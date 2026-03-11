from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import schemas, crud
from app.deps import get_db_session

router = APIRouter(prefix="/urls", tags=["URLs"])


@router.post("/", response_model=schemas.URLBase, status_code=status.HTTP_201_CREATED)
def register_url(data: schemas.URLCreate, db: Session = Depends(get_db_session)):
    return crud.create_url(db, data)


@router.get("/", response_model=list[schemas.URLBase])
def list_all_urls(db: Session = Depends(get_db_session)):
    return crud.get_urls(db)


@router.get("/{url_id}", response_model=schemas.URLBase)
def get_single_url(url_id: int, db: Session = Depends(get_db_session)):
    obj = crud.get_url(db, url_id)
    if not obj:
        raise HTTPException(status_code=404, detail="URL not found")
    return obj


@router.patch("/{url_id}", response_model=schemas.URLBase)
def update_url(url_id: int, data: schemas.URLUpdate, db: Session = Depends(get_db_session)):
    obj = crud.update_url(db, url_id, data)
    if not obj:
        raise HTTPException(status_code=404, detail="URL not found")
    return obj


@router.delete("/{url_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_url(url_id: int, db: Session = Depends(get_db_session)):
    ok = crud.delete_url(db, url_id)
    if not ok:
        raise HTTPException(status_code=404, detail="URL not found")
