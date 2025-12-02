import requests
from config.config import API_KEY, CITY, BASE_URL

def extract_weather():
    params = {"q": CITY, "appid": API_KEY}
    response = requests.get(BASE_URL, params=params)
    return response.json()
