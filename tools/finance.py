# tools/finance.py
import httpx
from tools.registry import ToolRegistry
from utils.retry import retry_async
from config import settings

@ToolRegistry.secure_tool("finance")
@retry_async(max_attempts=3, delay=2.0, exceptions=(httpx.RequestError, httpx.HTTPStatusError))
async def get_stock_price(ctx, symbol: str) -> str:
    """
    Fetch the real-time stock price for a given ticker symbol.
    """
    # 1. Force the protocol if missing from settings
    base = settings.finance_base_url
    if not base.startswith(('http://', 'https://')):
        base = f"https://{base}"
    
    # 2. Re-sanitize to prevent double slashes or missing slashes
    base = base.rstrip('/')
    
    # 3. Construct the 2026 MarketData Endpoint
    # Correct format: api.marketdata.app{symbol}/
    url = f"{base}/v1/stocks/quotes/{symbol.upper()}/"
    
    async with httpx.AsyncClient(timeout=10.0) as client:
        # Pass the token if it exists in your .env
        params = {"token": settings.finance_api_key} if settings.finance_api_key else {}
        
        # Log the actual URL for debugging if it fails again
        # print(f"DEBUG: Calling URL -> {url}") 
        
        res = await client.get(url, params=params)
        res.raise_for_status()
        
        data = res.json()
        
        # MarketData typical response: {"s": "ok", "last": [150.00], ...}
        price = data.get("last")
        if isinstance(price, list):
            price = price[0]
            
        if price is None:
            return f"Error: Price data missing for {symbol.upper()}"
            
        return f"The current price for {symbol.upper()} is ${float(price):.2f}"
