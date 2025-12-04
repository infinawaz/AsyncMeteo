from fastapi import FastAPI, HTTPException, Query
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from client import WeatherClient
import os

app = FastAPI()

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def read_index():
    return FileResponse('static/index.html')

@app.get("/api/weather")
async def get_weather(city: str = Query(..., description="City name to search for")):
    client = WeatherClient()
    try:
        # 1. Get coordinates
        coords = await client.get_coordinates(city)
        if not coords:
            raise HTTPException(status_code=404, detail="City not found")
        
        # 2. Get weather data
        weather = await client.get_weather(coords["latitude"], coords["longitude"])
        
        # 3. Get AQI data
        aqi = await client.get_aqi(coords["latitude"], coords["longitude"])
        
        return {
            "city": coords["name"],
            "country": coords["country"],
            "coordinates": {
                "lat": coords["latitude"],
                "long": coords["longitude"]
            },
            "weather": weather,
            "aqi": aqi
        }
    finally:
        await client.close()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
