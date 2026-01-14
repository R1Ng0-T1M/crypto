from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends
from sqlmodel import Session
from typing import Annotated
from sqlalchemy import desc, func, and_, Date
from datetime import date 

from database import create_db_and_tables, get_db
from models import Cryptos


app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.get("/cryptos/")
def get_cryptos(ticker: str, db: Annotated[Session, Depends(get_db)]):
    cryptos = db.query(Cryptos).filter_by(ticker=ticker).all()
    return cryptos

@app.get("/last_cryptos/")
def get_last_cryptos(ticker: str, db: Annotated[Session, Depends(get_db)]):
    last_cryptos = db.query(Cryptos).filter_by(ticker=ticker).order_by(
        desc(Cryptos.timestamp)
    ).first()
    return last_cryptos

@app.get("/date_cryptos/")
def get_date_cryptos(ticker: str, day: date, db: Annotated[Session, Depends(get_db)]):
    date_cryptos = db.query(Cryptos).filter(
        and_(
            Cryptos.ticker == ticker,
            func.date(Cryptos.timestamp) == day 
        )
    ).all()
    return date_cryptos
