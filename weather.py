import requests

def get_weather(lat, lon):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        current = data.get("current_weather")
        if current:
            temp = current.get("temperature")
            windspeed = current.get("windspeed")
            weathercode = current.get("weathercode")
            print(f"Current temperature: {temp}°C")
            print(f"Wind speed: {windspeed} km/h")
            print(f"Weather code: {weathercode} (Interpret weathercodes as needed)")
        else:
            print("Could not get current weather.")
    except Exception as e:
        print("Error fetching weather:", e)

if __name__ == "__main__":
    # Example: New York City approx coordinates
    lat = float(input("Enter latitude (e.g., 40.7128): "))
    lon = float(input("Enter longitude (e.g., -74.0060): "))
    get_weather(lat, lon)
