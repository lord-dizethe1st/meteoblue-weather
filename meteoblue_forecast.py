import requests
import pandas as pd
from datetime import datetime
from tabulate import tabulate


#Meteblue API Key
API_KEY       = "H9zMZKTyjo325VSf"

#Location Details (Coordinates, Town and the TimeZone use in that town)
LATITUDE = -33.9321  
LONGITUDE = 18.6301
LOCATION_NAME = "Bellvile South"
TIMEZONE      = "Africa%2FJohannesburg"


FORECAST_DAYS = 7
OUTPUT_CSV    = "weather_forecast.csv"

def build_url():
    """
    I am combininig  the basic-1h and solar-1h packages into one API call.
    basic-1h  → temperature, humidity, pressure, rainfall, wind
    solar-1h  → solar irradiance (GHI)
    """
    base = "https://my.meteoblue.com/packages/basic-1h_solar-1h"
    params =  (
        f"?lat={LATITUDE}"
        f"&lon={LONGITUDE}"
        f"&apikey={API_KEY}"
        f"&tz={TIMEZONE}"
        f"&forecast_days={FORECAST_DAYS}"
        f"&name={CITY_NAME}"
        f"&format=json"
    )
    return base + params



