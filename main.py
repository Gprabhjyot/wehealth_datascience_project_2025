from fastapi import FastAPI
import pandas as pd
import requests
import json
import uvicorn




app = FastAPI()

items= []

@app.get("/") # how we describe a path in fast API
def root(): # this function will be called
    return {"Hello" : "World"}

@app.get("/weather") #created a URI for weather
def fetch_weatherdata(common_name: str): #accepts common name as input
    """
    Step 1: Get the common name from the user; DONE
    Step 2: find the row in the CSV file for that common name
    Step 3: extract the associated region_json name
    Step 4: Find the rows for region_json name within tanzinza API
    Step 6: cleaning the weather data
    Step 5: return weather data to user
    :param Region_Json:
    :return:
    """
    df = pd.read_csv("tanzania_region_data.csv")
    common_name_col = "Common Name" # declaring columns
    region_col = "Region_Json"

    if common_name in df[common_name_col].values:
        # Get the row for the given common name
        row = df[df[common_name_col] == common_name].iloc[0]
        region_name = row[region_col]

    else:
        return "Error, Common name does not exist"

    api_url = "https://www.meteo.go.tz/jsons/map.json" #Tanzania weather data API
    try:
        response = requests.get(api_url) #calls that API
        json_data = response.json() #converts to json
        current_region_data = None
        for region in json_data[0]['features']:
            if region_name == region['properties']['name']:
                current_region_data = region
        if current_region_data is None:
            return "Unable to find Region data for given common name"
        obj = {"common_name": common_name, #dictionary key value store, cleaned data
               "region_name" : region_name,
               "low_temp" : current_region_data['properties']['min_t'],
               "high_temp" : current_region_data['properties']['max_t'],
               "sunrise" :  current_region_data['properties']['sun_up'],
               "sunset" :  current_region_data['properties']['sun_down'],
               "weather_details" :  current_region_data['properties']['icon']
               }

        return obj

    except requests.exceptions.RequestException as e: #try catch exception
        return f"An error occurred: {e}" #formated errors


if __name__ == '__main__':
   # user_input = input("Enter the Common Name: ").strip()
   # results = fetch_weatherdata(user_input)
   # print(results)
    uvicorn.run("main:app", host="127.0.0.1", port=8000, log_level="info", reload=True) # this is to run API server
    # comment out line 71 if needed as script

