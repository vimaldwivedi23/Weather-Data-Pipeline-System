# ETL Workflow Documentation

## 1. Introduction

The Weather Data Pipeline System follows the ETL (Extract, Transform, Load) process to collect, validate, and store weather information.

The ETL process converts raw API responses into structured weather records.

## 2. ETL Architecture

```text
OpenWeatherMap API
        |
        v
   Data Extraction
        |
        v
 Raw JSON Responses
        |
        v
 Data Transformation
        |
        v
  Data Validation
        |
        v
    Data Loading
        |
        v
   SQLite Database
```

## 3. Extract Phase

The extraction phase retrieves pending raw weather responses from the database.

Main operations:

- Fetch raw API responses.
- Retrieve response IDs and city IDs.
- Read JSON weather data.
- Handle extraction errors.

## 4. Transform Phase

The transformation phase converts raw JSON data into structured records.

Main operations:

- Parse JSON responses.
- Extract temperature, humidity, pressure, wind speed, and rainfall.
- Convert values into appropriate data types.
- Validate required weather fields.
- Reject invalid records.

## 5. Data Validation

The system performs validation checks to maintain data quality.

Validation rules include:

- Humidity must be between 0 and 100.
- Pressure must be greater than zero.
- Wind speed must be non-negative.
- Required weather fields must be available.
- Rainfall must be non-negative when provided.

Invalid records are marked as failed and their error messages are stored.

## 6. Load Phase

The loading phase stores validated weather records in the SQLite database.

Main operations:

- Insert valid weather records into `weather_records`.
- Update raw response processing status.
- Track successfully processed records.
- Record pipeline execution details.

## 7. Error Handling and Logging

The ETL pipeline includes error handling and logging.

- Invalid records are rejected.
- Failed response details are recorded.
- Pipeline execution status is tracked.
- Logs help identify processing errors.

## 8 Technical Implementation Details

### 8.1 Algorithms and Processing Logic

The project uses a sequential ETL processing approach.

**Extraction Algorithm**
- Connects to the SQLite database.
- Retrieves raw weather responses with `pending` status.
- Uses SQL SELECT queries to fetch unprocessed records.

**Transformation Algorithm**
- Converts JSON strings into Python dictionaries using `json.loads()`.
- Extracts temperature, humidity, pressure, wind speed, and rainfall.
- Performs numeric and range validation.
- Rejects invalid records and updates their processing status to `failed`.

**Loading Algorithm**
- Inserts validated weather records into the `weather_records` table.
- Updates raw response status to `processed`.
- Generates weather alerts based on configured threshold conditions.

### 8.2 Data Structures

The following Python data structures are used:

- **List:** Stores multiple extracted and transformed weather records.
- **Tuple:** Represents individual database records.
- **Dictionary:** Stores parsed JSON weather information and API request parameters.
- **String:** Stores timestamps, status values, and error messages.

### 8.3 Validation Rules

| Field | Validation |
|---|---|
| Temperature | Must be numeric |
| Humidity | Between 0 and 100 |
| Pressure | Must be positive |
| Wind Speed | Must be non-negative |
| Rainfall | Must be non-negative when available |

Invalid records are logged and marked as failed.

### 8.4 Weather Alert Logic

The system generates alerts using conditional threshold checks:

- High Temperature: Above 30°C
- High Humidity: Above 75%
- High Wind: Above 10 m/s

Duplicate alerts of the same type for the same city are prevented within a calendar day.

### 8.5 Database Operations

The application uses Python's `sqlite3` module to perform database operations.

Parameterized SQL queries are used for inserting and updating records.

### 8.6 Error Handling and Logging

The ETL pipeline handles JSON parsing errors, missing fields, invalid values, and other execution errors.

The logger records pipeline activities, validation failures, and execution errors.

### 8.7 Pipeline Execution Tracking

Every pipeline execution is recorded in the `pipeline_runs` table with:

- Run ID
- Start time
- Completion time
- Execution status
- Number of processed records
- Error message, if any

## 9. Conclusion

The ETL workflow automates weather data processing and ensures that validated records are stored in a structured SQLite database for further analytics and reporting.