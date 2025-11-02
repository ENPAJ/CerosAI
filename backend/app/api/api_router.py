from fastapi import APIRouter
from app.api.routes import users, products, sales, stocks

api_router = APIRouter()
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(products.router, prefix="/products", tags=["Products"])
api_router.include_router(sales.router, prefix="/sales", tags=["Sales"])
api_router.include_router(stocks.router, prefix="/stocks", tags=["Stocks"])
