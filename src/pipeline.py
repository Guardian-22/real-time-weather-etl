from .extract import extract_weather
from .transform import transform_weather
from .load import load_weather
import time

def run_pipeline():
    raw = extract_weather()
    clean = transform_weather(raw)
    load_weather(clean)
    print("Weather ETL executed successfully!")

if __name__ == "__main__":
    while True:
        run_pipeline()
        time.sleep(30)   # run every 30 seconds