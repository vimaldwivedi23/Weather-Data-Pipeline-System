
import logging
from config.config import LOG_FILE

# Configure logging system
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Create logger
logger = logging.getLogger("WeatherPipeline")
