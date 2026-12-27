
import sqlite3

from config.config import DATABASE_PATH, DATABASE_DIR

# Create database directory
DATABASE_DIR.mkdir(parents=True, exist_ok=True)

# Connect to SQLite database
conn = sqlite3.connect(DATABASE_PATH)

# Create cursor
cursor = conn.cursor()

# Create cities table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS cities (
        city_id INTEGER PRIMARY KEY AUTOINCREMENT,
        city_name TEXT NOT NULL UNIQUE,
        country TEXT NOT NULL DEFAULT 'India'
    )
''')
# Create weather_records table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS weather_records (
        record_id INTEGER PRIMARY KEY AUTOINCREMENT,
        city_id INTEGER NOT NULL,
        temperature REAL,
        humidity REAL,
        pressure REAL,
        wind_speed REAL,
        recorded_at TEXT NOT NULL,
        FOREIGN KEY (city_id) REFERENCES cities(city_id)
    )
''')
# Create raw_weather_responses table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS raw_weather_responses (
        response_id INTEGER PRIMARY KEY AUTOINCREMENT,
        city_id INTEGER NOT NULL,
        raw_response TEXT NOT NULL,
        fetched_at TEXT NOT NULL,
        processing_status TEXT DEFAULT 'pending',
        error_message TEXT,
        FOREIGN KEY (city_id) REFERENCES cities(city_id)
    )
''')
# Create pipeline_runs table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS pipeline_runs (
        run_id INTEGER PRIMARY KEY AUTOINCREMENT,
        started_at TEXT NOT NULL,
        completed_at TEXT,
        status TEXT NOT NULL DEFAULT 'running',
        records_fetched INTEGER DEFAULT 0,
        error_message TEXT
    )
''')
# Create weather_alerts table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS weather_alerts (
        alert_id INTEGER PRIMARY KEY AUTOINCREMENT,
        city_id INTEGER NOT NULL,
        alert_type TEXT NOT NULL,
        alert_message TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY (city_id) REFERENCES cities(city_id)
    )
''')
# Insert city records
cursor.executemany(
    "INSERT OR IGNORE INTO cities (city_name) VALUES (?)",
    [
        ("Jabalpur",),
        ("Bhopal",),
        ("Indore",),
        ("Delhi",),
        ("Mumbai",)
    ]
)
# Insert sample weather record
# cursor.execute(
#     """
#     INSERT INTO weather_records
#     (city_id, temperature, humidity, pressure, wind_speed, recorded_at)
#     VALUES (?, ?, ?, ?, ?, ?)
#     """,
#     (1, 28.5, 65, 1012.5, 12.3, "2026-12-21 20:00:00")
# )

# Remove duplicate sample record
cursor.execute(
    "DELETE FROM weather_records WHERE record_id = 2"
)
# Insert Bhopal weather record
# cursor.execute(
#     """
#     INSERT INTO weather_records
#     (city_id, temperature, humidity, pressure, wind_speed, recorded_at)
#     VALUES (?, ?, ?, ?, ?, ?)
#     """,
#     (2, 25.5, 70, 1010.5, 10.2, "2026-12-21 21:00:00")
# )

# Verify all database tables
cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name;
""")

tables = cursor.fetchall()
print("Database Tables:", tables)

# Verify saved raw API responses
cursor.execute("""
    SELECT
        cities.city_name,
        raw_weather_responses.processing_status,
        raw_weather_responses.fetched_at
    FROM raw_weather_responses
    INNER JOIN cities
    ON raw_weather_responses.city_id = cities.city_id;
""")

raw_data = cursor.fetchall()

print("Raw API Responses:", raw_data)
print("Total Raw Responses:", len(raw_data))

# Save database changes
conn.commit()
# Fetch all city records
cursor.execute("SELECT * FROM cities")

# Retrieve all records
cities = cursor.fetchall()

# Display city records
print(cities)
# Fetch weather records
cursor.execute("SELECT * FROM weather_records")

# Retrieve all weather records
weather_data = cursor.fetchall()

# Display weather records
print("Weather Records:", weather_data)

# Join cities and weather_records tables
cursor.execute("""
    SELECT
        cities.city_name,
        weather_records.temperature,
        weather_records.humidity
    FROM weather_records
    INNER JOIN cities
    ON weather_records.city_id = cities.city_id
""")

# Retrieve joined records
joined_data = cursor.fetchall()

# Display joined records
print("Joined Weather Data:", joined_data)

print("Cities table created and records inserted successfully!")

# Close database connection
conn.close()
