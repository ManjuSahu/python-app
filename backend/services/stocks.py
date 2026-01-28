import os;
import httpx;

# API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")
# if not API_KEY:
#     raise RuntimeError("ALPHA_VANTAGE_API_KEY environment variable not set")
BASE_URL = "https://www.alphavantage.co/query"

async def get_stock_price(symbol: str) -> dict:
    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": symbol,
        "apikey": "api-key"
    }

    async with httpx.AsyncClient() as client:
        print(f"api params: {params}")
        response = await client.get(BASE_URL, params=params)
        data = response.json()
        print(f"API Response: {data}")
        quote = data.get("Global Quote", {})
        return {
            "symbol": quote.get("01. symbol"),    
            "price": quote.get("05. price"),
            "change": quote.get("09. change"),
            "change_percent": quote.get("10. change percent"),
        }