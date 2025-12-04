# AsyncMeteo

AsyncMeteo is a full-stack weather application powered by FastAPI and the [Open-Meteo API](https://open-meteo.com/). It features a modern, responsive frontend and provides detailed weather metrics including Air Quality Index (AQI).

## Features

- **Modern Frontend**: Glassmorphism design with responsive UI.
- **Detailed Weather**: Temperature, Wind Speed, Wind Direction, Humidity, and Weather Code.
- **Air Quality Index (AQI)**: Real-time AQI data with color-coded indicators.
- **City Search**: Built-in geocoding to search for any city worldwide.
- **Asynchronous**: Built on `aiohttp` and `FastAPI` for high performance.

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
   pip install fastapi uvicorn aiohttp
   ```

## Usage

### Run the Application

Start the FastAPI server:
```bash
uvicorn app:app --reload
```

Open your browser and navigate to: [http://localhost:8000](http://localhost:8000)

### API Usage

You can also use the API endpoints directly:

- **Get Weather**: `GET /api/weather?city={city_name}`

Example:
```bash
curl "http://localhost:8000/api/weather?city=London"
```

## License

MIT
