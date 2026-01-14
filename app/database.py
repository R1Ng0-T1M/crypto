from sqlmodel import SQLModel, create_engine, Session
from fastapi import Depends
from typing import Annotated, Generator
from config import get_settings

# Retrieve settings
settings = get_settings()

engine = create_engine(settings.database_url, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_db() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session
