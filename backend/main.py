import os
from backend.services.stocks import get_stock_price
import asyncio
from fastapi import FastAPI

app = FastAPI()
@app.get("/stock/{symbol}")
async def read_stock(symbol: str):
    stock = await get_stock_price(symbol)
    return stock


# price = asyncio.run(get_stock_price("AAPL"))
# print(f"Stock price: {price}")