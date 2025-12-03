# client.py
import aiohttp
import asyncio

class WeatherClient:
    def __init__(self):
        self.base_url = "https://api.open-meteo.com/v1/forecast"
        self.session = None

    async def get_weather(self, latitude: float, longitude: float):
        """
        Fetches the current temperature for a specific lat/long.
        """
        # 1. Create a session if it doesn't exist yet
        if self.session is None:
            self.session = aiohttp.ClientSession()

        # 2. Define the parameters for the API
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current_weather": "true"
        }

        async with self.session.get(self.base_url, params=params) as response:
            data = await response.json()
            return data["current_weather"]["temperature"]

    async def close(self):
        """Closes the session to free up resources."""
        if self.session:
            await self.session.close()