# Tanzania Weather Data API (Wehealth Integration)

This project fetches and processes weather data for regions in Tanzania,
mapping common district names to their corresponding Wehealth CID and region identifiers. 
It provides a cleaned JSON/dictionary output that can be integrated into the Wehealth app.

## Project structure 

- **`main.py`**  
  API/Script (depending on which section is toggled on/off) that connects to the Tanzania Meteorological Authority (https://www.meteo.go.tz) and:
    - Accesses raw weather data.
    - Converts the response into JSON.
    - Creates a cleaned dictionary (key-value store) for use in applications.
- **`gis_tanzania_associated_names.py`**  
  Script that fetches GIS data, maps common names to the associated **Wehealth CID** and **Region**, and prepares the mapping for downstream use.

- **`tanzania_region_data.csv`**  
  Reference CSV file containing district *common names*, their associated **Region_json names**, and Wehealth IDs.

- **`requirements.txt`**  
  Dependencies required to run the project:
    - `fastapi`
    - `uvicorn`
    - `pandas`
    - `requests`

---

## Workflow

The overall process follows these steps:

1. **Get the common name** from the user. 
2. **Find the row** in the CSV file for that common name.
3. **Extract the associated `region_json` name**.
4. **Fetch weather data** from the Tanzania API for that `region_json` name.
5. **Clean the weather data** (formatting, filtering, structuring).
6. **Return the weather data** as a JSON/dictionary response.

---

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt

2. Run the API (from project root):
    ```bash
    uvicorn main:app --reload

3. Interact with the API at:
    ```bash
    http://127.0.0.1:8000/docs

# Kenya Weather Data API (Wehealth Integration)

This project fetches and processes weather data for **cities in Kenya** using the official
Kenya Meteorological Department API (https://meteo.go.ke).  
It dynamically extracts the list of available cities directly from the API (no CSV required)
and provides cleaned JSON responses for integration with the Wehealth app.

## Project structure

- **`kenya_main.py`**  
  API/Script that:
    - Connects to the Kenya Meteorological Department API.
    - Extracts all available cities from the API.
    - Validates user input against that list.
    - Returns cleaned JSON weather data for the requested city.

---

## Workflow

1. **Get the city name** from the user (query parameter `city_input`).
2. **Fetch weather data** from the Kenya API.
3. **Extract available cities** dynamically.
4. **Validate user input** against the list of cities.
5. **Return clean weather data** for that city (temperature, condition, date, icon, etc.).

---

## How to Run (Kenya)

1. Install dependencies:
   ```bash
   pip install -r requirements.txt

2. Interact with the API at:
    ```bash
    http://127.0.0.1:8000/docs


   