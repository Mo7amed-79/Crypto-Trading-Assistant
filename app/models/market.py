from pydantic import BaseModel

class Price(BaseModel):
    symbol: str
    price: float
