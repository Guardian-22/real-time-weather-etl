# Real-Time Weather ETL & Dashboard 

## Real-Time Weather ETL Pipeline & Live Streamlit Dashboard

This project implements a real-time Weather Data ETL (Extract–Transform–Load) pipeline combined with a live updating Streamlit dashboard.
It continuously fetches weather data from the OpenWeather API, processes and stores it in a SQLite database, and visualizes temperature, humidity, and wind speed trends in real time.
The ETL pipeline supports graceful shutdown, and the dashboard auto-refreshes every 30 seconds, making it ideal for data engineering demos, learning projects, and live data visualization.

# 🚀 Project Architecture

    API → Extract → Transform → Load → SQLite DB → Streamlit Dashboard


Extract: Fetches live weather data from OpenWeather API

Transform: Cleans and converts units (Kelvin → Celsius)

Load: Stores the transformed data into weather.db

Dashboard: Streamlit app auto-refreshes charts every 30 seconds

# 📁 Project Structure
```lua
real-time-weather-etl/
│── src/
|   ├── __init__.py
│   ├── pipeline.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│── dashboard/
│   └── app.py
│── config/
|   ├── __init__.py
│   └── config.py
│── run_pipeline.bat
│── .env
│── requirements.txt
│── README.md
│── data/ (ignored)
|── main.py
```

# 🔧 Setup Instructions
## 1️⃣ Clone Repository
```bash
git clone <your-repo-url>
cd weather-etl-pipeline
```
## 2️⃣ Install Dependencies (using uv or pip)

### Using uv (recommended)
```bash
uv sync
    or
uv add -r requirements.txt
```
### Using pip
```bash
pip install -r requirements.txt
```

## 3️⃣ Create .env File

Create a file named .env in the root folder:
```ini
API_KEY=your_openweather_api_key
CITY=Pune
```
# ▶️ Run the Entire Application (ETL + Dashboard Together)
## Using uv:

```bash
uv run python main.py
```
## Using pip:
```bash
python main.py
```
# Run Modules Manually

## Run the ETL Pipeline

This fetches fresh weather data and stores it in SQLite.

### Option 1 – Using .bat file
double-click run_pipeline.bat

### Option 2 – Using terminal
```bash
uv run python -m src.pipeline
```
## Start Streamlit Dashboard
```bash
uv run streamlit run dashboard/app.py
```

The dashboard will:

Read the latest 50 entries from the database

Auto-update charts every 30 seconds  

Display temperature, humidity, wind speed trends

Show latest raw data table

# 📊 Features
✔️ Fully automated ETL pipeline

fetches and stores live weather data.

✔️ Real-time dashboard

Streamlit auto refreshes to show latest readings.

✔️ Graceful Shutdown***

Pressing `Ctrl+C` in the main terminal automatically terminates both the ETL process and the Streamlit server cleanly.

✔️ Persistent storage

SQLite database stores every weather entry with a timestamp.

✔️ Highly readable charts

Line charts for:

Temperature

Humidity

Wind Speed


# 📦 Database

SQLite DB automatically creates:

| Column     | Type     |
| ---------- | -------- |
| city       | TEXT     |
| temp       | REAL     |
| humidity   | REAL     |
| wind_speed | REAL     |
| timestamp  | DATETIME |


Stored at:

data/weather.db

▶️ Example Output

Temperature rising/falling over time

Humidity variation

Wind speed changes

Auto refreshed table