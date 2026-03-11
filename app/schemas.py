import datetime as dt
from pydantic import BaseModel, HttpUrl, EmailStr, ConfigDict


class URLCreate(BaseModel):
    url: HttpUrl
    email: EmailStr


class URLUpdate(BaseModel):
    is_active: bool | None = None
    email: EmailStr | None = None


class URLBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    url: str
    email: str
    is_active: bool
    created_at: dt.datetime


class URLCheckBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    timestamp: dt.datetime
    status_code: int | None
    response_time_ms: float | None
    is_up: bool
    error_message: str | None


class URLWithChecks(URLBase):
    checks: list[URLCheckBase] = []


class UptimeStats(BaseModel):
    url_id: int
    uptime_percentage: float
    total_checks: int
    successful_checks: int
