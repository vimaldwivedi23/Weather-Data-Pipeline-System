import sqlite3
import json
from datetime import datetime

from config.config import DATABASE_PATH
from src.logger import logger

def start_pipeline_run():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Insert a new pipeline run
    cursor.execute("""
        INSERT INTO pipeline_runs
        (started_at, status, records_fetched)
        VALUES (?, ?, ?)
    """, (
        datetime.now().isoformat(),
        "running",
        0
    ))

    run_id = cursor.lastrowid

    conn.commit()
    conn.close()

    logger.info(f"Pipeline run started: {run_id}")

    return run_id
def finish_pipeline_run(run_id, status, records_fetched, error_message=None):

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Update pipeline run details
    cursor.execute("""
        UPDATE pipeline_runs
        SET completed_at = ?,
            status = ?,
            records_fetched = ?,
            error_message = ?
        WHERE run_id = ?
    """, (
        datetime.now().isoformat(),
        status,
        records_fetched,
        error_message,
        run_id
    ))

    conn.commit()
    conn.close()

    logger.info(f"Pipeline run completed: {run_id}, Status: {status}")    

def extract_data():

    logger.info("Starting data extraction")

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Fetch pending raw weather responses
    cursor.execute("""
        SELECT response_id, city_id, raw_response
        FROM raw_weather_responses
        WHERE processing_status = 'pending'
    """)

    raw_data = cursor.fetchall()
    logger.info(f"Total records extracted: {len(raw_data)}")

    conn.close()

    return raw_data

def update_failed_record(response_id, error_message, db_path=DATABASE_PATH):

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Update failed response status and error message
    cursor.execute("""
        UPDATE raw_weather_responses
        SET processing_status = 'failed',
            error_message = ?
        WHERE response_id = ?
    """, (str(error_message), response_id))

    conn.commit()
    conn.close()

    print("Failed record updated:", response_id)



def transform_data(raw_data):

    logger.info("Starting data transformation")
    transformed_records = []

    for record in raw_data:

        response_id, city_id, raw_response = record

        try:
            # Convert JSON string into Python dictionary
            weather_data = json.loads(raw_response)

            # Extract required weather information
            temperature = weather_data["main"]["temp"]
            humidity = weather_data["main"]["humidity"]
            pressure = weather_data["main"]["pressure"]
            wind_speed = weather_data["wind"]["speed"]

            # Extract rainfall if available
            rainfall_data = weather_data.get("rain", {})
            rainfall = rainfall_data.get("1h") if isinstance(rainfall_data, dict) else None

            # Validate weather data
            if not all(isinstance(value, (int, float)) for value in [
                temperature, humidity, pressure, wind_speed
            ]):
                raise ValueError("Weather values must be numeric")

            if not 0 <= humidity <= 100:
                raise ValueError("Humidity must be between 0 and 100")

            if pressure <= 0:
                raise ValueError("Pressure must be positive")

            if wind_speed < 0:
                raise ValueError("Wind speed cannot be negative")

            if rainfall is not None and (
                not isinstance(rainfall, (int, float)) or rainfall < 0
            ):
                raise ValueError("Rainfall must be a non-negative number")

            # Store cleaned weather information
            cleaned_record = (
                response_id,
                city_id,
                temperature,
                humidity,
                pressure,
                wind_speed,
                rainfall
            )

            transformed_records.append(cleaned_record)

        except (ValueError, TypeError, KeyError) as error:
            print(f"Validation failed for response {response_id}: {error}")
            logger.error(f"Validation failed for response {response_id}: {error}")
            update_failed_record(response_id, error)

    logger.info(f"Total valid records transformed: {len(transformed_records)}")
    return transformed_records


    logger.info(f"Total valid records transformed: {len(transformed_records)}")
    return transformed_records


def save_alert(cursor, city_id, alert_type, alert_message):

    cursor.execute("""
        INSERT INTO weather_alerts
        (city_id, alert_type, alert_message, created_at)
        SELECT ?, ?, ?, ?
        WHERE NOT EXISTS (
            SELECT 1
            FROM weather_alerts
            WHERE city_id = ?
            AND alert_type = ?
            AND date(created_at) = date('now', 'localtime')
        )
    """, (
        city_id,
        alert_type,
        alert_message,
        datetime.now().isoformat(),
        city_id,
        alert_type
    ))


def generate_weather_alert(cursor, city_id, temperature, humidity, wind_speed):

    if temperature > 30:
        save_alert(
            cursor, city_id,
            "High Temperature",
            f"Temperature is {temperature}°C"
        )

    if humidity > 75:
        save_alert(
            cursor, city_id,
            "High Humidity",
            f"Humidity is {humidity}%"
        )

    if wind_speed > 10:
        save_alert(
            cursor, city_id,
            "High Wind",
            f"Wind speed is {wind_speed} m/s"
        )



def load_data(cleaned_data):

    logger.info("Starting data loading")
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    for record in cleaned_data:

        response_id, city_id, temperature, humidity, pressure, wind_speed, rainfall = record

        # Generate weather alerts
        generate_weather_alert(
            cursor,
            city_id,
            temperature,
            humidity,
            wind_speed
        )

        # Insert cleaned weather data including rainfall
        cursor.execute("""
            INSERT INTO weather_records
            (city_id, temperature, humidity, pressure, wind_speed, rainfall, recorded_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            city_id,
            temperature,
            humidity,
            pressure,
            wind_speed,
            rainfall,
            datetime.now().isoformat()
        ))

        # Update raw response processing status
        cursor.execute("""
            UPDATE raw_weather_responses
            SET processing_status = 'processed'
            WHERE response_id = ?
        """, (response_id,))

    conn.commit()

    logger.info(f"Total records loaded: {len(cleaned_data)}")

    conn.close()

    print("Cleaned weather records saved successfully!")

if __name__ == "__main__":

    run_id = start_pipeline_run()
    records_processed = 0

    try:

        # Step 1: Extract raw weather data
        raw_data = extract_data()

        print("Total Extracted Records:", len(raw_data))

        # Step 2: Transform raw data
        cleaned_data = transform_data(raw_data)

        print("\nTransformed Weather Records:")

        for record in cleaned_data:
            print(record)

        records_processed = len(cleaned_data)

        # Step 3: Load cleaned data into database
        load_data(cleaned_data)

        # Step 4: Update successful pipeline run
        finish_pipeline_run(run_id, "success", records_processed)

    except Exception as error:

        # Update failed pipeline run
        finish_pipeline_run(
            run_id,
            "failed",
            records_processed,
            str(error)
        )

        logger.exception("Pipeline execution failed")

        print("Pipeline Failed:", error)