
import sqlite3

from config.config import DATABASE_PATH
def get_average_temperature():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            c.city_name,
            AVG(w.temperature)
        FROM weather_records w
        JOIN cities c
            ON w.city_id = c.city_id
        GROUP BY c.city_name
    """)

    results = cursor.fetchall()

    conn.close()

    return results

def get_highest_average_temperature():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Find the city with the highest average temperature
    cursor.execute("""
        SELECT
            c.city_name,
            ROUND(AVG(w.temperature), 2) AS average_temperature
        FROM weather_records w
        JOIN cities c
            ON w.city_id = c.city_id
        GROUP BY c.city_name
        ORDER BY average_temperature DESC
        LIMIT 1
    """)

    result = cursor.fetchone()

    conn.close()

    return result

def get_temperature_extremes():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Find maximum and minimum temperature for each city
    cursor.execute("""
        SELECT
            c.city_name,
            MAX(w.temperature) AS maximum_temperature,
            MIN(w.temperature) AS minimum_temperature
        FROM weather_records w
        JOIN cities c
            ON w.city_id = c.city_id
        GROUP BY c.city_name
        ORDER BY c.city_name
    """)

    results = cursor.fetchall()

    conn.close()

    return results

def get_average_humidity():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Calculate average humidity for each city
    cursor.execute("""
        SELECT
            c.city_name,
            ROUND(AVG(w.humidity), 2) AS average_humidity
        FROM weather_records w
        JOIN cities c
            ON w.city_id = c.city_id
        GROUP BY c.city_name
        ORDER BY average_humidity DESC
    """)

    results = cursor.fetchall()

    conn.close()

    return results

def get_daily_temperature_trends():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Calculate daily average temperature across all cities
    cursor.execute("""
        SELECT
            DATE(recorded_at) AS record_date,
            ROUND(AVG(temperature), 2) AS average_temperature
        FROM weather_records
        GROUP BY DATE(recorded_at)
        ORDER BY record_date
    """)

    results = cursor.fetchall()

    conn.close()

    return results


def get_last_30_days_temperature_trends():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Get daily average temperature for the last 30 days
    cursor.execute("""
        SELECT
            DATE(recorded_at) AS record_date,
            ROUND(AVG(temperature), 2) AS average_temperature
        FROM weather_records
        WHERE DATE(recorded_at) >= DATE('now', '-30 days')
        GROUP BY DATE(recorded_at)
        ORDER BY record_date
    """)

    results = cursor.fetchall()

    conn.close()

    return results


def get_peak_temperature_hours():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Find the hour with the highest average temperature for each city
    cursor.execute("""
        SELECT
            city_name,
            hour,
            average_temperature
        FROM (
            SELECT
                c.city_name,
                STRFTIME('%H', w.recorded_at) AS hour,
                ROUND(AVG(w.temperature), 2) AS average_temperature,
                ROW_NUMBER() OVER (
                    PARTITION BY c.city_name
                    ORDER BY AVG(w.temperature) DESC
                ) AS rank
            FROM weather_records w
            JOIN cities c
                ON w.city_id = c.city_id
            GROUP BY c.city_name, hour
        )
        WHERE rank = 1
        ORDER BY city_name
    """)

    results = cursor.fetchall()

    conn.close()

    return results

def get_humidity_rainfall_correlation():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Fetch records where rainfall data is available
    cursor.execute("""
        SELECT humidity, rainfall
        FROM weather_records
        WHERE rainfall IS NOT NULL
    """)

    results = cursor.fetchall()
    conn.close()

    # Check whether sufficient data is available
    if len(results) < 2:
        return "Insufficient rainfall data for correlation analysis"

    # Calculate correlation using Python statistics
    import statistics

    humidity_values = [row[0] for row in results]
    rainfall_values = [row[1] for row in results]

    try:
        correlation = statistics.correlation(
            humidity_values,
            rainfall_values
        )
        return round(correlation, 2)

    except statistics.StatisticsError:
        return "Correlation cannot be calculated"

def get_seasonal_temperature_extremes():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            CASE
                WHEN CAST(STRFTIME('%m', recorded_at) AS INTEGER)
                     IN (12, 1, 2) THEN 'Winter'

                WHEN CAST(STRFTIME('%m', recorded_at) AS INTEGER)
                     IN (3, 4, 5) THEN 'Summer'

                WHEN CAST(STRFTIME('%m', recorded_at) AS INTEGER)
                     IN (6, 7, 8, 9) THEN 'Monsoon'

                ELSE 'Autumn'
            END AS season,

            ROUND(MAX(temperature), 2),
            ROUND(MIN(temperature), 2)

        FROM weather_records

        GROUP BY season
        ORDER BY MAX(temperature) DESC
    """)

    results = cursor.fetchall()
    conn.close()

    return results        