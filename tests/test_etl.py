import json
import unittest
from unittest.mock import patch

from src.etl import transform_data


class TestETLValidation(unittest.TestCase):

    # Create valid weather data for testing
    def create_weather_data(self, humidity=65, pressure=1015):
        weather_data = {
            "main": {
                "temp": 25,
                "humidity": humidity,
                "pressure": pressure
            },
            "wind": {
                "speed": 5
            }
        }

        return json.dumps(weather_data)

    # Test valid weather data
    def test_valid_weather_data(self):

        raw_response = self.create_weather_data()

        test_data = [
            (1000, 1, raw_response)
        ]

        result = transform_data(test_data)

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0][2], 25)
        self.assertEqual(result[0][3], 65)

    # Test invalid humidity
    @patch("src.etl.update_failed_record")
    def test_invalid_humidity(self, mock_update):

        raw_response = self.create_weather_data(humidity=150)

        test_data = [
            (999, 1, raw_response)
        ]

        result = transform_data(test_data)

        self.assertEqual(result, [])
        mock_update.assert_called_once()

    # Test missing pressure field
    @patch("src.etl.update_failed_record")
    def test_missing_pressure(self, mock_update):

        weather_data = {
            "main": {
                "temp": 25,
                "humidity": 65
            },
            "wind": {
                "speed": 5
            }
        }

        raw_response = json.dumps(weather_data)

        test_data = [
            (1001, 1, raw_response)
        ]

        result = transform_data(test_data)

        self.assertEqual(result, [])
        mock_update.assert_called_once()


if __name__ == "__main__":
    unittest.main()