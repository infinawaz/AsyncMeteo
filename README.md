# AsyncMeteo

AsyncMeteo is a simple asynchronous Python client for fetching weather data using the [Open-Meteo API](https://open-meteo.com/).

## Features

- Asynchronous requests using `aiohttp`.
- Fetches current temperature for given coordinates.
- Concurrent fetching support.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/AsyncMeteo.git
   cd AsyncMeteo
   ```

2. Create and activate a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   # Windows
   .\venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install aiohttp
   ```

## Usage

See `test.py` for a complete example.

```python
import asyncio
from client import WeatherClient

async def main():
    client = WeatherClient()
    
    # Fetch weather for London
    temp = await client.get_weather(51.50, -0.12)
    print(f"London Temperature: {temp}°C")
    
    await client.close()

if __name__ == "__main__":
    asyncio.run(main())
```

## License

MIT
