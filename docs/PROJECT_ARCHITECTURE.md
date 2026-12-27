# Weather Data Pipeline System – Architecture Documentation

## 1. Introduction

The Weather Data Pipeline System is an automated data engineering application designed to collect, process, validate, and store real-time weather data from multiple cities using the OpenWeatherMap API.

The system follows the ETL (Extract, Transform, Load) architecture and uses SQLite for data storage.

## 2. System Architecture

The project follows these major processing stages:

1. Data Collection
2. Data Extraction
3. Data Transformation
4. Data Validation
5. Data Loading
6. Data Analytics
7. Reporting and Monitoring

## 3. Architecture Workflow

```text
OpenWeatherMap API
        |
        v
   API Client
        |
        v
 Raw Weather Responses
        |
        v
   ETL Pipeline
        |
        v
 Data Transformation
        |
        v
  Data Validation
        |
        v
   SQLite Database
        |
        v
    Analytics
        |
        v
 Reports and Alerts
        |
        v
 System Monitoring
```

## 4. Main Components

### 4.1 API Client

- Connects to the OpenWeatherMap API.
- Fetches current weather information for five cities.
- Stores raw API responses in the database.

### 4.2 Database Module

- Creates and manages SQLite database tables.
- Maintains city information.
- Stores raw and processed weather records.
- Tracks pipeline execution history.

### 4.3 ETL Pipeline

The ETL pipeline performs three major operations:

**Extract**
- Retrieves pending raw weather responses.

**Transform**
- Converts JSON responses into structured records.
- Extracts temperature, humidity, pressure, wind speed, and rainfall.
- Validates weather data.

**Load**
- Stores valid transformed records in the weather_records table.
- Updates processing status.

### 4.4 Validation Module

- Checks required weather fields.
- Validates humidity range.
- Checks pressure and wind speed values.
- Handles invalid and missing data.

### 4.5 Analytics Module

- Calculates average temperature by city.
- Identifies temperature extremes.
- Analyzes humidity.
- Generates temperature trends.

### 4.6 Reporter Module

- Generates weather analytics reports.
- Displays current weather snapshots.
- Displays weather alerts.
- Saves the complete dashboard to a text report.

### 4.7 Monitoring Module

- Checks database connectivity.
- Verifies required database tables.
- Checks the latest pipeline execution.
- Displays overall system health.

### 4.8 Scheduler Module

- Runs the ETL pipeline automatically.
- Supports scheduled execution at configured intervals.

## 5. Database Architecture

The system uses SQLite with five main tables:

| Table | Purpose |
|---|---|
| cities | Stores city details |
| raw_weather_responses | Stores original API responses |
| weather_records | Stores processed weather data |
| pipeline_runs | Tracks pipeline execution |
| weather_alerts | Stores weather alerts |

## 6. Error Handling and Logging

- Handles API and data processing errors.
- Records failed weather responses.
- Maintains application logs.
- Tracks pipeline execution status.

## 7. Conclusion

The Weather Data Pipeline System demonstrates an end-to-end data engineering workflow using Python, REST APIs, ETL processing, SQLite, data validation, analytics, automated reporting, and system monitoring.