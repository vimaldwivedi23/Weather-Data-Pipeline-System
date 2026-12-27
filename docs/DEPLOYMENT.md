# Deployment Guide

## 1. Introduction

This document explains how to set up and run the Weather Data Pipeline System on a local computer.

## 2. System Requirements

- Python 3.10 or above
- SQLite database
- Internet connection
- OpenWeatherMap API key
- Visual Studio Code (recommended)

## 3. Project Setup

Clone the project repository:

```powershell
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```powershell
cd Weather_Data_Pipeline
```

## 4. Install Dependencies

Install the required Python packages:

```powershell
python -m pip install -r requirements.txt
```

## 5. Environment Configuration

Create a `.env` file in the project root directory.

Add your OpenWeatherMap API key:

```text
OPENWEATHER_API_KEY=your_api_key_here
```

Replace the placeholder with your own API key. Do not share or upload this file to GitHub.

## 6. Run the Application

Run the following commands from the project root directory.

**Step 1: Fetch weather data**

```powershell
python -m src.api_client
```

**Step 2: Execute the ETL pipeline**

```powershell
python -m src.etl
```

**Step 3: Generate the weather dashboard and report**

```powershell
python -c "from src.reporter import generate_complete_dashboard; generate_complete_dashboard()"
```

**Step 4: Run automated scheduling**

```powershell
python -m src.scheduler
```

The scheduler runs the pipeline automatically according to the configured interval.

## 7. Run Tests

Execute the test suite:

```powershell
python -m unittest discover -s tests -v
```

## 8. Output Files

The application stores its outputs in the following locations:

- `database/weather_data.db` – Weather database
- `logs/pipeline.log` – Application logs
- `reports/weather_report.txt` – Generated weather report

## 9. Security Considerations

- Keep API credentials inside the `.env` file.
- Never upload `.env` to a public repository.
- Keep `.env` listed in `.gitignore`.
- Do not expose API keys in screenshots or documentation.

## 10. Conclusion

The Weather Data Pipeline System can be configured and executed locally using the steps described in this guide.