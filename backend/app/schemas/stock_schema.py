from pydantic import BaseModel

class StockBase(BaseModel):
    product_id: int
    quantity: int

class StockCreate(StockBase):
    pass

class StockResponse(StockBase):
    id: int

    class Config:
        orm_mode = True
