import sqlite3

from contextlib import redirect_stdout
from io import StringIO
from config.config import DATABASE_PATH

# Import system monitoring function
from src.monitor import run_health_check

# Import analytics functions for weather report generation
from src.analytics import (
    get_average_temperature,
    get_highest_average_temperature,
    get_temperature_extremes,
    get_average_humidity,
    get_last_30_days_temperature_trends
)


def get_database_statistics():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Get total weather records
    cursor.execute("""
        SELECT COUNT(*)
        FROM weather_records
    """)

    total_records = cursor.fetchone()[0]

    # Get total cities
    cursor.execute("""
        SELECT COUNT(*)
        FROM cities
    """)

    total_cities = cursor.fetchone()[0]

    # Get total pipeline runs
    cursor.execute("""
        SELECT COUNT(*)
        FROM pipeline_runs
    """)

    total_runs = cursor.fetchone()[0]

    conn.close()

    return total_records, total_cities, total_runs

def generate_weather_report():

    total_records, total_cities, total_runs = get_database_statistics()

    print("\n" + "=" * 40)
    print("       WEATHER DATA PIPELINE SYSTEM")
    print("=" * 40)

    print("\nDATABASE STATISTICS")
    print("-" * 40)

    print(f"Total Weather Records: {total_records}")
    print(f"Cities Tracked: {total_cities}")
    print(f"Total Pipeline Runs: {total_runs}")

    print("\n" + "=" * 40)


def save_weather_report():

    total_records, total_cities, total_runs = get_database_statistics()

    pipeline = get_pipeline_status()
    weather_data = get_latest_weather_snapshot()
    alerts = get_weather_alerts()

    report = f"""
==================================================
       WEATHER DATA PIPELINE SYSTEM
==================================================

SYSTEM STATUS
----------------------------------------
"""

    if pipeline:
        started_at, completed_at, status, records, error = pipeline

        report += f"""
Last Run: {started_at}
Completed At: {completed_at}
Status: {status.upper()}
Records Processed: {records}
Last Error: {error if error else 'None'}
"""
    else:
        report += "\nNo pipeline runs found.\n"

    report += """
🌤️ CURRENT WEATHER SNAPSHOT
----------------------------------------
"""

    for city, temperature, humidity, rainfall in weather_data:

        rainfall_text = (
            f"{rainfall} mm" if rainfall is not None
            else "Not Available"
        )

        report += f"""
📍 {city}
   Temperature: {temperature}°C
   Humidity: {humidity}%
   Rainfall: {rainfall_text}
"""

    report += """
----------------------------------------

📅 RECENT WEATHER ALERTS
----------------------------------------
"""

    if alerts:
        for city, alert_type, message in alerts:
            report += f"• {alert_type}: {city} ({message})\n"
    else:
        report += "No weather alerts found.\n"

    report += f"""
----------------------------------------

DATABASE STATISTICS
----------------------------------------
Total Weather Records: {total_records}
Cities Tracked: {total_cities}
Total Pipeline Runs: {total_runs}

==================================================
"""

    from config.config import REPORT_DIR

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    report_path = REPORT_DIR / "weather_report.txt"

    with open(report_path, "w", encoding="utf-8") as file:
        file.write(report)

    print("Complete weather report saved successfully!")
    print(f"Report Location: {report_path}")

def get_latest_weather_snapshot():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            c.city_name,
            w.temperature,
            w.humidity,
            w.rainfall
        FROM weather_records w
        JOIN cities c
            ON w.city_id = c.city_id
        WHERE w.record_id IN (
            SELECT MAX(record_id)
            FROM weather_records
            GROUP BY city_id
        )
        ORDER BY c.city_name
    """)

    results = cursor.fetchall()
    conn.close()

    return results

def display_weather_snapshot():

    weather_data = get_latest_weather_snapshot()

    print("\n🌤️ CURRENT WEATHER SNAPSHOT")
    print("-" * 40)

    for city, temperature, humidity, rainfall in weather_data:

        rainfall_text = (
            f"{rainfall} mm" if rainfall is not None
            else "Not Available"
        )

        print(f"\n📍 {city}")
        print(f"   Temperature: {temperature}°C")
        print(f"   Humidity: {humidity}%")
        print(f"   Rainfall: {rainfall_text}")

    print("\n" + "-" * 40)


def get_weather_alerts():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            c.city_name,
            a.alert_type,
            a.alert_message
        FROM weather_alerts a
        JOIN cities c
            ON a.city_id = c.city_id
        ORDER BY a.alert_id DESC
        LIMIT 10
    """)

    results = cursor.fetchall()
    conn.close()

    return results    


def display_weather_alerts():

    alerts = get_weather_alerts()

    print("\n📅 RECENT WEATHER ALERTS:")
    print("-" * 40)

    if not alerts:
        print("No weather alerts today.")

    else:
        for city, alert_type, message in alerts:
            print(f"• {alert_type}: {city} ({message})")

    print("-" * 40)

def get_pipeline_status():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        started_at,
        completed_at,
        status,
        records_fetched,
        error_message
    FROM pipeline_runs
    ORDER BY run_id DESC
    LIMIT 1
""")

    result = cursor.fetchone()
    conn.close()

    return result 

def display_pipeline_status():

    result = get_pipeline_status()

    print("\nSYSTEM STATUS")
    print("-" * 40)

    if result is None:
        print("Status: No pipeline runs found")
        return

    started_at, completed_at, status, records, error = result

    print(f"Last Run: {started_at}")
    print(f"Completed At: {completed_at}")
    print(f"Status: {status.upper()}")
    print(f"Records Processed: {records}")
    print(f"Last Error: {error if error else 'None'}")

    print("-" * 40) 

#Analytics report
def display_analytics_report():

    print("\n" + "=" * 50)
    print("          WEATHER ANALYTICS REPORT")
    print("=" * 50)

    # Display average temperature by city
    print("\n1. AVERAGE TEMPERATURE BY CITY")
    print("-" * 40)

    for city, temperature in get_average_temperature():
        print(f"{city}: {round(temperature, 2)}°C")

    # Display city with highest average temperature
    print("\n2. HIGHEST AVERAGE TEMPERATURE")
    print("-" * 40)

    result = get_highest_average_temperature()

    if result:
        print(f"{result[0]}: {result[1]}°C")

    # Display maximum and minimum temperatures
    print("\n3. TEMPERATURE EXTREMES")
    print("-" * 40)

    for city, maximum, minimum in get_temperature_extremes():
        print(f"{city}: Maximum {maximum}°C | Minimum {minimum}°C")

    # Display average humidity by city
    print("\n4. AVERAGE HUMIDITY BY CITY")
    print("-" * 40)

    for city, humidity in get_average_humidity():
        print(f"{city}: {humidity}%")

    # Display last 30 days temperature trends
    print("\n5. LAST 30 DAYS TEMPERATURE TRENDS")
    print("-" * 40)

    trends = get_last_30_days_temperature_trends()

    if trends:
        for date, temperature in trends:
            print(f"{date}: {temperature}°C")
    else:
        print("No historical data available.")

    print("\n" + "=" * 50)
    print("       ANALYTICS REPORT COMPLETED")
    print("=" * 50)

def generate_complete_dashboard():

    # Capture dashboard output in memory
    output = StringIO()

    with redirect_stdout(output):

        print("\n" + "=" * 50)
        print("       WEATHER DATA PIPELINE SYSTEM")
        print("=" * 50)

        # Display pipeline status
        display_pipeline_status()
        # Display system health check
        run_health_check()

        # Display current weather
        display_weather_snapshot()

        # Display weather alerts
        display_weather_alerts()

        # Display database statistics
        generate_weather_report()

        # Display weather analytics
        display_analytics_report()

        print("\n" + "=" * 50)
        print("          DASHBOARD COMPLETED")
        print("=" * 50)

    # Get complete dashboard text
    report = output.getvalue()

    # Create reports directory if it does not exist
    from config.config import REPORT_DIR

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    report_path = REPORT_DIR / "weather_report.txt"

    # Save dashboard report
    with open(report_path, "w", encoding="utf-8") as file:
        file.write(report)

    # Display dashboard on terminal
    print(report)

    print("Complete dashboard saved successfully!")
    print(f"Report Location: {report_path}")


