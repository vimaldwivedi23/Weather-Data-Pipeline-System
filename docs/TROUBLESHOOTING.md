# Troubleshooting Guide

This document explains common issues that may occur while running the Weather Data Pipeline System and their possible solutions.

## 1. API Connection Error

**Problem:** The application cannot connect to the OpenWeatherMap API.

**Possible Solutions:**
- Check your internet connection.
- Verify that the API service is accessible.
- Run the API client again.

## 2. Invalid API Key

**Problem:** The API returns an authentication error.

**Possible Solutions:**
- Check the API key in the `.env` file.
- Ensure the API key is correctly configured.
- Make sure the `.env` file is in the project root directory.

## 3. Database Connection Error

**Problem:** The application cannot connect to the SQLite database.

**Possible Solutions:**
- Check whether the `database` folder exists.
- Verify the database file path.
- Ensure the application has permission to access the database.

## 4. Missing Python Packages

**Problem:** Python displays a `ModuleNotFoundError`.

**Solution:**

Install the project dependencies:

```powershell
python -m pip install -r requirements.txt
```

## 5. ETL Validation Error

**Problem:** Weather records fail during data validation.

**Possible Solutions:**
- Check the raw API response.
- Verify temperature, humidity, pressure, and wind speed values.
- Review the error message in the pipeline logs.

## 6. Scheduler Error

**Problem:** The scheduled pipeline does not execute successfully.

**Possible Solutions:**
- Check the scheduler configuration.
- Verify that Python is installed correctly.
- Review `logs/pipeline.log` for error details.

## 7. Log File Issues

**Problem:** Expected log messages are not available.

**Possible Solutions:**
- Check whether the `logs` directory exists.
- Verify the logger configuration.
- Check file permissions.

## 8. General Debugging

For general debugging:

1. Check the terminal output.
2. Review `logs/pipeline.log`.
3. Verify database records.
4. Run the test suite.

Run all project tests:

```powershell
python -m unittest discover -s tests -v
```

## Conclusion

This guide provides basic troubleshooting steps to identify and resolve common issues in the Weather Data Pipeline System.