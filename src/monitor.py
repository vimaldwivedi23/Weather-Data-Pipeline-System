import sqlite3

from config.config import DATABASE_PATH


def check_database_connection():

    try:
        # Connect to the weather database
        connection = sqlite3.connect(DATABASE_PATH)

        # Close the database connection
        connection.close()

        print("Database Connection: HEALTHY")
        return True

    except sqlite3.Error as error:

        print(f"Database Connection: FAILED - {error}")
        return False

def check_database_tables():

    required_tables = [
        "cities",
        "weather_records",
        "raw_weather_responses",
        "pipeline_runs",
        "weather_alerts"
    ]

    try:
        # Connect to the weather database
        connection = sqlite3.connect(DATABASE_PATH)
        cursor = connection.cursor()

        # Get all existing table names
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        )

        existing_tables = [row[0] for row in cursor.fetchall()]

        # Check for missing tables
        missing_tables = [
            table for table in required_tables
            if table not in existing_tables
        ]

        connection.close()

        if not missing_tables:
            print("Database Tables: HEALTHY")
            return True

        print(f"Missing Tables: {missing_tables}")
        return False

    except sqlite3.Error as error:
        print(f"Database Tables Check: FAILED - {error}")
        return False

def check_last_pipeline_run():

    try:
        # Connect to the weather database
        connection = sqlite3.connect(DATABASE_PATH)
        cursor = connection.cursor()

        # Get the latest pipeline run
        cursor.execute("""
            SELECT status, records_fetched, error_message
            FROM pipeline_runs
            ORDER BY started_at DESC
            LIMIT 1
        """)

        result = cursor.fetchone()
        connection.close()

        if result is None:
            print("Pipeline Status: WARNING - No pipeline runs found")
            return False

        status, records, error = result

        if status == "success":
            print("Pipeline Status: HEALTHY")
            print(f"Records Processed: {records}")
            return True

        print(f"Pipeline Status: FAILED - {error}")
        return False

    except sqlite3.Error as error:
        print(f"Pipeline Check: FAILED - {error}")
        return False

def run_health_check():

    print("\n" + "=" * 45)
    print("       SYSTEM HEALTH CHECK")
    print("=" * 45)

    # Check database connection
    database_status = check_database_connection()

    # Check required database tables
    tables_status = check_database_tables()

    # Check latest pipeline run
    pipeline_status = check_last_pipeline_run()

    # Check overall system health
    if database_status and tables_status and pipeline_status:
        print("\nOverall System Status: HEALTHY")
    else:
        print("\nOverall System Status: WARNING")

    print("=" * 45)        