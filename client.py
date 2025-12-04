# client.py
import aiohttp
import asyncio

class WeatherClient:
    def __init__(self):
        self.base_url = "https://api.open-meteo.com/v1/forecast"
        self.geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"
        self.aqi_url = "https://air-quality-api.open-meteo.com/v1/air-quality"
        self.session = None

    async def _ensure_session(self):
        if self.session is None:
            self.session = aiohttp.ClientSession()

    async def get_weather(self, latitude: float, longitude: float):
        """
        Fetches current weather details for a specific lat/long.
        """
        await self._ensure_session()

        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current_weather": "true",
            "hourly": "relativehumidity_2m,weathercode,windspeed_10m,winddirection_10m"
        }

        async with self.session.get(self.base_url, params=params) as response:
            data = await response.json()
            current = data.get("current_weather", {})
            
            # Get humidity from hourly data (taking the current hour roughly)
            # This is a simplification; for production we might want to match exact time
            humidity = 0
            if "hourly" in data and "relativehumidity_2m" in data["hourly"]:
                humidity = data["hourly"]["relativehumidity_2m"][0]

            return {
                "temperature": current.get("temperature"),
                "windspeed": current.get("windspeed"),
                "winddirection": current.get("winddirection"),
                "weathercode": current.get("weathercode"),
                "humidity": humidity
            }

    async def get_coordinates(self, city_name: str):
        """
        Fetches coordinates for a given city name.
        """
        await self._ensure_session()
        
        params = {
            "name": city_name,
            "count": 1,
            "language": "en",
            "format": "json"
        }
        
        async with self.session.get(self.geocoding_url, params=params) as response:
            data = await response.json()
            if "results" in data and data["results"]:
                result = data["results"][0]
                return {
                    "name": result["name"],
                    "latitude": result["latitude"],
                    "longitude": result["longitude"],
                    "country": result.get("country", "")
                }
            return None

    async def get_aqi(self, latitude: float, longitude: float):
        """
        Fetches Air Quality Index (AQI) for a specific lat/long.
        """
        await self._ensure_session()
        
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "us_aqi" # Using US AQI as a standard
        }
        
        async with self.session.get(self.aqi_url, params=params) as response:
            data = await response.json()
            if "current" in data:
                return data["current"]["us_aqi"]
            return None

    async def close(self):
        """Closes the session to free up resources."""
        if self.session:
            await self.session.close()