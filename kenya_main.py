from fastapi import FastAPI
import pandas as pd
import requests
import json
import uvicorn



app = FastAPI()

@app.get("/")
def root():
    return {"Hello": "World"}

@app.get("/weather")
def fetch_weatherdata(city_input: str):
    """
    Step 1: Fetch all weather data from Kenya Meteorological API
    Step 2: Extract available cities
    Step 3: Validate city_input against cities from API
    Step 4: Return clean weather data for that city
    """

    api_url = "https://meteo.go.ke/weather/home-weather-forecast/"
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        json_data = response.json()

        # Gather all cities from API
        all_cities = []
        for collection in json_data.get("data", []):
            for feature in collection.get("features", []):
                city = feature.get("properties", {}).get("city")
                if city and city not in all_cities:
                    all_cities.append(city)

        # Validate input
        if city_input.title() not in all_cities:
            return {
                "error": f"'{city_input}' not found in Kenya Met API. "
                         f"Available cities include: {', '.join(all_cities[:10])}..."
            }

        # Search and return clean weather info
        for collection in json_data.get("data", []):
            for feature in collection.get("features", []):
                props = feature.get("properties", {})
                if props.get("city", "").lower() == city_input.lower():
                    return {
                        "city": props.get("city"),
                        "date": props.get("date"),
                        "period": props.get("effective_period_label"),
                        "condition": props.get("condition_label"),
                        "icon": props.get("condition_symbol_url"),
                        "temp_max": props.get("air_temperature_max"),
                        "temp_min": props.get("air_temperature_min"),
                    }

        return {"error": f"No weather data found for '{city_input}'"}

    except requests.RequestException as e:
        return {"error": f"Failed to fetch weather data: {e}"}

if __name__ == "__main__":
    # CLI mode for testing without running uvicorn
    user_input = input("Enter the City Name: ").strip()
    results = fetch_weatherdata(city_input=user_input)
    print(results)

    # Uncomment this to run as an API server
    # uvicorn.run("kenya_main:app", host="127.0.0.1", port=8000, log_level="info", reload=True)

