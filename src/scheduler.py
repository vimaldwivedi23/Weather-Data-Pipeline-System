import time
import subprocess

from src.logger import logger
from src.api_client import get_weather
from config.config import CITIES, SCHEDULE_INTERVAL

def collect_weather_data():

    logger.info("Starting scheduled weather collection")

    for city in CITIES:

        try:
            get_weather(city)

        except Exception as error:
            logger.error(f"Weather collection failed for {city}: {error}")

    logger.info("Weather collection completed")

def run_etl_pipeline():

    logger.info("Starting ETL pipeline")

    try:
        subprocess.run(
            ["python", "-m", "src.etl"],
            check=True
        )

        logger.info("ETL pipeline executed successfully")

    except subprocess.CalledProcessError as error:
        logger.error(f"ETL pipeline failed: {error}")
        raise
def run_scheduler():

    logger.info("Weather scheduler started")

    while True:

        try:
            collect_weather_data()

            run_etl_pipeline()

        except Exception as error:
            logger.exception(f"Scheduled cycle failed: {error}")

        logger.info("Waiting for next scheduled run")

        time.sleep(SCHEDULE_INTERVAL)

def test_scheduler():

    logger.info("Starting one-time scheduler test")

    collect_weather_data()

    run_etl_pipeline()

    logger.info("One-time scheduler test completed")        

if __name__ == "__main__":

    print("WEATHER DATA PIPELINE SCHEDULER")
    print("1. Test Mode")
    print("2. Automatic Mode")

    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        test_scheduler()

    elif choice == "2":
        run_scheduler()

    else:
        print("Invalid choice!")