# Database Entity Relationship Diagram

## 1. Overview

The Weather Data Pipeline System uses a relational SQLite database with five tables.

The `cities` table is the central table connected to weather records, raw API responses, and weather alerts.

## 2. ER Diagram

```mermaid
erDiagram
    CITIES ||--o{ WEATHER_RECORDS : has
    CITIES ||--o{ RAW_WEATHER_RESPONSES : receives
    CITIES ||--o{ WEATHER_ALERTS : generates

    CITIES {
        INTEGER city_id PK
        TEXT city_name
        TEXT country
    }

    WEATHER_RECORDS {
        INTEGER record_id PK
        INTEGER city_id FK
        REAL temperature
        REAL humidity
        REAL pressure
        REAL wind_speed
        TEXT recorded_at
        REAL rainfall
    }

    RAW_WEATHER_RESPONSES {
        INTEGER response_id PK
        INTEGER city_id FK
        TEXT raw_response
        TEXT fetched_at
        TEXT processing_status
        TEXT error_message
    }

    PIPELINE_RUNS {
        INTEGER run_id PK
        TEXT started_at
        TEXT completed_at
        TEXT status
        INTEGER records_fetched
        TEXT error_message
    }

    WEATHER_ALERTS {
        INTEGER alert_id PK
        INTEGER city_id FK
        TEXT alert_type
        TEXT alert_message
        TEXT created_at
    }
```

## 3. Table Relationships

1. Cities and Weather Records: One city can have multiple weather records.
2. Cities and Raw Weather Responses: One city can have multiple raw API responses.
3. Cities and Weather Alerts: One city can generate multiple weather alerts.
4. Pipeline Runs: Stores information about individual ETL pipeline executions.

## 4. Primary and Foreign Keys

- Primary Keys: `city_id`, `record_id`, `response_id`, `run_id`, `alert_id`.
- Foreign Keys: `city_id` in `weather_records`, `raw_weather_responses`, and `weather_alerts`.

## 5. Conclusion

The database design maintains relationships between city information, weather records, API responses, and weather alerts. Pipeline execution details are stored separately in the `pipeline_runs` table.