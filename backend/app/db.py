import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

url = URL.create(
    "postgresql+psycopg",
    username="app",
    password=os.environ["POSTGRES_PASSWORD"],
    host=os.getenv("DB_HOST", "127.0.0.1"),
    database="support",
)
engine = create_engine(url)
SessionLocal = sessionmaker(engine)


class Base(DeclarativeBase):
    pass
