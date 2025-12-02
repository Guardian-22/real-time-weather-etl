import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
CITY = os.getenv("CITY", "Pune")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"
DB_PATH = "data/weather.db"
