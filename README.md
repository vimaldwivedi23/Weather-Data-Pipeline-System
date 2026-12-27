# Weather Data Pipeline System

## Project Overview

The Weather Data Pipeline System is an automated data engineering project that collects real-time weather data from the OpenWeatherMap API for multiple cities.

The system extracts, transforms, validates, and stores weather data in an SQLite database.

It also provides data analytics, automated weather reports, weather alerts, logging, and system health monitoring.

## Key Objectives

- Collect real-time weather data from multiple cities.
- Build an automated ETL pipeline.
- Store weather data in an SQLite database.
- Validate data quality and handle errors.
- Generate weather analytics and reports.
- Monitor pipeline health and execution status.

## Key Features

### 1. Weather Data Collection
- Fetches real-time weather data using OpenWeatherMap API.
- Collects weather information from five cities.

### 2. ETL Pipeline
- Extracts raw weather data.
- Transforms and cleans extracted data.
- Loads validated records into SQLite database.

### 3. Database Management
- Uses SQLite for data storage.
- Maintains normalized database tables.
- Stores raw API responses and processed weather records.

### 4. Data Validation
- Validates temperature, humidity, pressure, and wind speed.
- Handles missing and invalid data.
- Tracks failed API responses.

### 5. Data Analytics
- Calculates average temperature by city.
- Identifies highest average temperature.
- Analyzes temperature extremes.
- Generates daily temperature trends.
- Analyzes average humidity.

### 6. Reporting and Monitoring
- Generates automated weather reports.
- Creates weather alerts.
- Monitors database and pipeline health.
- Maintains execution logs.

### 7. Automated Scheduling
- Supports scheduled pipeline execution.
- Runs weather data collection at configured intervals.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| SQLite | Database management |
| SQL | Data querying and analysis |
| OpenWeatherMap API | Real-time weather data |
| Requests | API communication |
| Python-dotenv | Environment variable management |
| Logging | Error and activity tracking |
| Unittest | Automated testing |
| VS Code | Development environment |

## Project Configuration

- Data Source: OpenWeatherMap API
- Database: SQLite
- Number of Cities: 5
- Pipeline Schedule: Every 1 hour
- Python Version: Python 3.14

## Project Structure

```text
Weather_Data_Pipeline/
│
├── config/
│   └── config.py
│
├── database/
│   └── weather_data.db
│
├── docs/
│   ├── PROJECT_ARCHITECTURE.md
│   ├── DATABASE_SCHEMA.md
│   ├── API_INTEGRATION.md
│   ├── ETL_WORKFLOW.md
│   ├── TROUBLESHOOTING.md
│   ├── DEPLOYMENT.md
│   ├── ER_DIAGRAM.md
│   └── screenshots/
│
├── logs/
│   └── pipeline.log
│
├── reports/
│   └── weather_report.txt
│
├── scripts/
│   └── check_schema.py
│
├── src/
│   ├── database.py
│   ├── api_client.py
│   ├── etl.py
│   ├── logger.py
│   ├── scheduler.py
│   ├── analytics.py
│   ├── reporter.py
│   └── monitor.py
│
├── tests/
│   ├── test_etl.py
│   └── test_logger.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Project Structure Explanation

- `config/`: Stores project configuration settings.
- `database/`: Contains the SQLite database.
- `docs/`: Contains technical project documentation and screenshots.
- `logs/`: Stores pipeline execution logs.
- `reports/`: Stores generated weather reports.
- `scripts/`: Contains utility scripts.
- `src/`: Contains the main application modules.
- `tests/`: Contains automated unit tests.
- `.env`: Stores API credentials and environment variables. This file must not be uploaded to GitHub.
- `.env.example`: Provides an example environment configuration.
- `.gitignore`: Excludes sensitive and unnecessary files.
- `requirements.txt`: Lists project dependencies.

## Installation and Setup

### Prerequisites

- Python 3.14 or later
- Visual Studio Code
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/vimaldwivedi23/Weather-Data-Pipeline-System.git
```

### Step 2: Navigate to Project Folder

```bash
cd Weather-Data-Pipeline-System
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure API Key

Create a `.env` file in the project root directory.

Add the following variable:

```env
OPENWEATHER_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual OpenWeatherMap API key.

**Important:** Never upload your `.env` file or API key to GitHub. The `.env.example` file is provided as a configuration template.

## How to Run the Project

Run all commands from the project root directory.

### 1. Fetch Weather Data

```bash
python -m src.api_client
```

### 2. Run ETL Pipeline

```bash
python -m src.etl
```

### 3. Generate Complete Dashboard

```bash
python -c "from src.reporter import generate_complete_dashboard; generate_complete_dashboard()"
```

### 4. Run Scheduler

```bash
python -m src.scheduler
```

### 5. Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

## Database Design

The project uses SQLite to store weather information and pipeline execution details.

### Database Tables

| Table Name | Description |
|---|---|
| cities | Stores city information |
| weather_records | Stores processed weather data |
| raw_weather_responses | Stores raw API responses |
| pipeline_runs | Tracks ETL pipeline executions |
| weather_alerts | Stores generated weather alerts |

### Database Features

- Relational database structure.
- Primary and foreign key relationships.
- Stores raw and processed weather data separately.
- Maintains pipeline execution history.
- Supports historical weather analysis.

## Testing and Quality Assurance

The project includes automated unit tests using Python's unittest framework.

### ETL Validation Tests

- Valid weather data validation.
- Invalid humidity detection.
- Missing pressure field detection.

### Logger Tests

- Logger configuration verification.
- Info message logging.
- Warning message logging.
- Error message logging.

### Test Results

- Total Tests: 7
- Passed: 7
- Failed: 0

All seven automated tests passed successfully.

## Analytics and Reporting

The system provides weather analytics based on stored database records.

Key analytical features:

- Average temperature by city.
- Highest average temperature.
- Maximum and minimum temperature analysis.
- Average humidity by city.
- Last 30 days temperature trends.
- Seasonal temperature analysis.
- Peak temperature hours.
- Humidity and rainfall correlation analysis.

Some historical analytics may show limited results when sufficient historical weather or rainfall data is not available.

## System Monitoring

The project includes health checks to monitor:

- Database connectivity.
- Required database tables.
- Latest pipeline execution status.
- Number of records processed.

## Future Improvements

- Add more cities for weather collection.
- Build an interactive analytics dashboard.
- Improve historical weather analysis.
- Add more automated data quality tests.
- Deploy the pipeline to a cloud environment.

## Author

**Maharshi Dhar Dwivedi**

MCA Student | Aspiring Data Analyst | Python Developer

Project: Weather Data Pipeline System

## Project Status

Core development, automated testing, analytics, reporting, and monitoring have been implemented.
