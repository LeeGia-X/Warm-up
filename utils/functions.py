from datetime import datetime
import requests

def get_current_datetime():
    return datetime.now().strftime('%Y-%m-%d %H:%M:%S')

def calculator(operation, a, b):
    if operation == 'add':
        return a + b
    elif operation == 'subtract':
        return a - b
    elif operation == 'multiply':
        return a * b
    elif operation == 'divide':
        if b == 0:
            return 'Error: division by zero'
        return a / b
    else:
        return 'Error: unknown operation'   

def get_weather(city):    
    # Get lat/lon
    try:
        geo = requests.get(
            "https://nominatim.openstreetmap.org/search",
            params={"q": city, "format": "json"},
            headers={'User-Agent': 'YourApp/1.0'}
        )
        geo.raise_for_status()
        result = geo.json()
        if not result:
            return f"Could not find location for '{city}'."
        lat = result[0]["lat"]
        lon = result[0]["lon"]
    except Exception as e:
        return f"Error looking up location: {e}"
    # Get weather
    try:
        weather = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": lat,
                "longitude": lon,
                "current_weather": "true"
            }
        )
        weather.raise_for_status()
        w = weather.json().get("current_weather")
        if not w:
            return f"No weather data received for {city}."
        temp = w["temperature"]
        wind = w["windspeed"]
        desc = w.get("weathercode", "")
        return f"Current weather in {city}: {temp}°C, wind {wind} km/h. (Weather code: {desc})"
    except Exception as e:
        return f"Error fetching weather: {e}"