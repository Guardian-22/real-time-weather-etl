def transform_weather(raw):
    return {
        "city": raw["name"],
        "temp": raw["main"]["temp"] - 273.15,
        "humidity": raw["main"]["humidity"],
        "wind_speed": raw["wind"]["speed"]
    }
