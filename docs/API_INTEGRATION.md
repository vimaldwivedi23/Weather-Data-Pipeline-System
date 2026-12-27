# API Integration Documentation

## 1. API Overview

This project uses the OpenWeatherMap Current Weather API to collect real-time weather information for multiple cities.

**API Provider:** OpenWeatherMap  
**API Type:** REST API  
**HTTP Method:** GET  
**Data Format:** JSON

## 2. API Endpoint

```text
https://api.openweathermap.org/data/2.5/weather
```

This endpoint provides current weather information for a specified city.

## 3. Request Parameters

| Parameter | Description | Example |
|---|---|---|
| q | City name | Jabalpur |
| appid | OpenWeatherMap API key | Stored in .env |
| units | Measurement system | metric |

**Note:** The API key is stored securely in the `.env` file and is not hardcoded in the source code.

## 4. Example API Request

```text
GET https://api.openweathermap.org/data/2.5/weather?q=Jabalpur&appid=YOUR_API_KEY&units=metric
```

Replace `YOUR_API_KEY` with your own API key. Never publish the actual key.

## 5. Example API Response

The following is a simplified illustrative JSON response:

```json
{
  "name": "Jabalpur",
  "main": {
    "temp": 25.47,
    "humidity": 61,
    "pressure": 1016
  },
  "wind": {
    "speed": 1.54
  },
  "weather": [
    {
      "main": "Clouds",
      "description": "scattered clouds"
    }
  ]
}
```

Actual values and weather conditions vary with time and location.

## 6. Data Collection

The application collects weather information for five cities:

- Jabalpur
- Bhopal
- Indore
- Delhi
- Mumbai

The API client uses Python Requests to send HTTP GET requests.

## 7. Data Processing and Storage

The original JSON API response is stored in the `raw_weather_responses` table.

The ETL pipeline subsequently processes, validates, transforms, and loads cleaned weather records into the SQLite database.

## 8. Error Handling

The API client includes:

- HTTP error handling using `raise_for_status()`.
- Request timeout of 10 seconds.
- Exception handling for request failures.
- Application logging for API operations.

## 9. API Configuration

The API key is loaded from the environment file using `python-dotenv`.

Environment variable:

```text
OPENWEATHER_API_KEY=your_api_key_here
```

The actual `.env` file must not be uploaded to GitHub.

## 10. Official API Reference

https://openweathermap.org/current

## 11. Conclusion

The OpenWeatherMap API integration enables the project to collect current weather data from multiple cities and store original API responses for further ETL processing and analysis.