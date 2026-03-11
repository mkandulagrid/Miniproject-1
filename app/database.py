from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Session

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username="<username>",
    password="<postgrespassword>",
    host="/tmp",
    database="<database name>",
)

print(f"[database] Using: {DATABASE_URL}")

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()