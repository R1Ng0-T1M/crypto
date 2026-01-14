from sqlmodel import Session, Field, SQLModel
from datetime import datetime


class Cryptos(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    ticker: str
    current_price: float
    timestamp: datetime 
