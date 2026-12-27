import unittest
import logging

from src.logger import logger


class TestLogger(unittest.TestCase):

    # Test logger configuration
    def test_logger_configuration(self):

        self.assertIsInstance(logger, logging.Logger)

    # Test info logging
    def test_info_logging(self):

        with self.assertLogs(logger, level="INFO") as log:
            logger.info("Weather pipeline started")

        self.assertIn("Weather pipeline started", log.output[0])

    # Test warning logging
    def test_warning_logging(self):

        with self.assertLogs(logger, level="WARNING") as log:
            logger.warning("Weather data is incomplete")

        self.assertIn("Weather data is incomplete", log.output[0])

    # Test error logging
    def test_error_logging(self):

        with self.assertLogs(logger, level="ERROR") as log:
            logger.error("API connection failed")

        self.assertIn("API connection failed", log.output[0])


if __name__ == "__main__":
    unittest.main()