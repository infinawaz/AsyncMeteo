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

        # ---------------------------------------------------------
        # TODO: WRITE YOUR CODE HERE
        # ---------------------------------------------------------
        # logic needed:
        # 1. Use 'await self.session.get(...)' with the url and params
        # 2. Use 'await response.json()' to get the data
        # 3. Extract the temperature from data["current_weather"]["temperature"]
        # 4. Return the temperature
        
        # REMOVE THIS 'pass' WHEN YOU START CODING
        pass 
        # ---------------------------------------------------------

    async def close(self):
        """Closes the session to free up resources."""
        if self.session:
            await self.session.close()