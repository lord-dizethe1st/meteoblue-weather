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