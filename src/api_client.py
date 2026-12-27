import os
import sqlite3
import requests
from datetime import datetime
from dotenv import load_dotenv
from config.config import CITIES, DATABASE_PATH
from src.logger import logger

# Load environment variables
load_dotenv()

# Get API key
API_KEY = os.getenv("OPENWEATHER_API_KEY")

# Define API URL
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def save_raw_response(city, raw_response):

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Get city ID from database
    cursor.execute(
        "SELECT city_id FROM cities WHERE city_name = ?",
        (city,)
    )

    city_result = cursor.fetchone()

    if city_result is None:
        print("City not found in database:", city)
        conn.close()
        return

    city_id = city_result[0]

    # Save original API response
    cursor.execute("""
        INSERT INTO raw_weather_responses
        (city_id, raw_response, fetched_at, processing_status)
        VALUES (?, ?, ?, ?)
    """, (
        city_id,
        raw_response,
        datetime.now().isoformat(),
        "pending"
    ))

    conn.commit()
    conn.close()

    print("Raw response saved for:", city)

def get_weather(city):

    logger.info(f"Fetching weather data for {city}")

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)

        response.raise_for_status()
        raw_response = response.text

        weather_data = response.json()
        logger.info(f"Weather data fetched successfully for {city}")
        save_raw_response(city, raw_response)

        
        # Extract rainfall data from the API response
        rainfall_data = weather_data.get("rain", {})

        # Get rainfall recorded in the last hour
        rainfall = rainfall_data.get("1h", 0)

        # Display complete API response
        print("Complete Weather API Response:")
        print(weather_data)

        # Display rainfall information
        print("Rainfall:", rainfall, "mm")


    except requests.exceptions.RequestException as error:
        print("API Error:", error)
        logger.error(f"API Error for {city}: {error}")


if __name__ == "__main__":
    for city in CITIES:
        print("\nFetching weather for:", city)
        get_weather(city)
