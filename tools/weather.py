# tools/weather.py
import httpx
from tools.registry import ToolRegistry
from config import settings
from utils.retry import retry_async


@ToolRegistry.secure_tool("weather")
@retry_async(max_attempts=3, delay=2.0, exceptions=(httpx.RequestError, httpx.HTTPStatusError))
async def get_weather(ctx, city: str) -> str:
    """
    Fetches live weather data for a city using Open-Meteo API.
    """
    async with httpx.AsyncClient(timeout=10.0) as client:
        # 1️⃣ Geocoding
        geo_params = {"name": city, "count": 1, "language": "en", "format": "json"}
        geo_res = await client.get(settings.geo_base_url, params=geo_params)
        geo_res.raise_for_status()
        
        results = geo_res.json().get('results')
        if not results:
            return f"Error: Could not find location for '{city}'."
        
        loc = results[0]
        lat, lon = loc['latitude'], loc['longitude']

        # 2️⃣ Weather
        w_params = {"latitude": lat, "longitude": lon, "current_weather": True}
        w_res = await client.get(settings.weather_base_url, params=w_params)
        w_res.raise_for_status()
        
        temp = w_res.json()['current_weather']['temperature']
        return f"The REAL-TIME temperature in {loc['name']} is {temp}°C."
