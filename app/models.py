import datetime as dt
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


def utc_now() -> dt.datetime:
    return dt.datetime.now(dt.UTC)

class MonitoredURL(Base):
    __tablename__ = "monitored_urls"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        default=utc_now,
        nullable=False,
    )

    checks = relationship(
        "URLCheck",
        back_populates="monitored_url",
        cascade="all, delete-orphan",
        lazy="select",
    )


class URLCheck(Base):
    __tablename__ = "url_checks"

    id = Column(Integer, primary_key=True, index=True)
    url_id = Column(Integer,ForeignKey("monitored_urls.id", ondelete="CASCADE"),nullable=False,)
    timestamp = Column(DateTime(timezone=True),default=utc_now,index=True,nullable=False,)
    status_code = Column(Integer, nullable=True)
    response_time_ms = Column(Float, nullable=True)
    is_up = Column(Boolean, default=False, nullable=False)
    error_message = Column(String, nullable=True)

    monitored_url = relationship("MonitoredURL", back_populates="checks")