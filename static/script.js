const searchBtn = document.getElementById('searchBtn');
const cityInput = document.getElementById('cityInput');
const weatherCard = document.getElementById('weatherCard');
const loading = document.getElementById('loading');
const errorMsg = document.getElementById('errorMsg');

// Elements to update
const cityNameEl = document.getElementById('cityName');
const tempEl = document.getElementById('temp');
const windEl = document.getElementById('wind');
const humidityEl = document.getElementById('humidity');
const aqiEl = document.getElementById('aqi');
const aqiValEl = document.getElementById('aqiVal');

searchBtn.addEventListener('click', fetchWeather);
cityInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') fetchWeather();
});

async function fetchWeather() {
    const city = cityInput.value.trim();
    if (!city) return;

    // Reset UI
    weatherCard.style.display = 'none';
    errorMsg.style.display = 'none';
    loading.style.display = 'block';

    try {
        const response = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
        
        if (!response.ok) {
            throw new Error('City not found or API error');
        }

        const data = await response.json();
        updateUI(data);
    } catch (err) {
        errorMsg.textContent = err.message;
        errorMsg.style.display = 'block';
    } finally {
        loading.style.display = 'none';
    }
}

function updateUI(data) {
    cityNameEl.textContent = `${data.city}, ${data.country}`;
    tempEl.textContent = `${data.weather.temperature}°C`;
    windEl.textContent = `${data.weather.windspeed} km/h`;
    humidityEl.textContent = `${data.weather.humidity}%`;
    
    const aqi = data.aqi;
    aqiValEl.textContent = aqi !== null ? aqi : 'N/A';
    
    // Color code AQI
    let aqiColor = 'white';
    if (aqi <= 50) aqiColor = '#00e400'; // Good
    else if (aqi <= 100) aqiColor = '#ffff00'; // Moderate
    else if (aqi <= 150) aqiColor = '#ff7e00'; // Unhealthy for Sensitive Groups
    else if (aqi <= 200) aqiColor = '#ff0000'; // Unhealthy
    else if (aqi <= 300) aqiColor = '#8f3f97'; // Very Unhealthy
    else aqiColor = '#7e0023'; // Hazardous

    aqiEl.style.backgroundColor = aqiColor;
    if (aqi > 50) aqiEl.style.color = '#333'; // Dark text for lighter backgrounds
    else aqiEl.style.color = 'white';

    weatherCard.style.display = 'block';
}
