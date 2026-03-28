import requests
import pandas as pd
from datetime import datetime
from tabulate import tabulate
from dotenv import load_dotenv
import os


#Meteblue API Key
load_dotenv()
API_KEY = os.getenv("METEOBLUE_API_KEY")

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
        f"&name={LOCATION_NAME}"
        f"&format=json"
    )
    return base + params

def fetchForecast_url(url):
    #Sends a request to the meteoblue API and returens the JSON response
    print(f"\n Requesting meteoblue API for {LOCATION_NAME}...")
    print(f"URL : {url}\n")

    try:
        response = requests.get(url, timeout= 30)
        response.raise_for_status()
        print("Data fetched succesfully!\n")
        return response.json()
    
    except requests.exceptions.HTTPError as e:
        print(f"[ERROR] HTTP error: {e}")
        print("             Check your API key or package name")
        exit(1)
    
    except requests.exceptions.ConnectionError:
        print("[ERROR] No Internet connection error. Please check your network.")
        exit(1)

    except requests.exceptions.Timeout:
        print("[ERROR] Request timed out. Please try again")
        exit(1)

def parse_forecast(data):
    """
    Extracts weather parameters from the API JSON response
    and returns a pandas DataFrame.
    """
    d1h = data.get("data_1h", {})

    if not d1h:
        print("[ERROR] No hourly data found in API response.")
        exit(1)
    
    df = pd.DataFrame({
        "DateTime":               d1h.get("time", []),
        "Solar_Irradiance (W/m²)": d1h.get("ghi_backwards", []),
        "Temperature (°C)":        d1h.get("temperature", []),
        "Humidity (%)":            d1h.get("relativehumidity", []),
        "Pressure (hPa)":          d1h.get("sealevelpressure", []),
        "Rainfall (mm)":           d1h.get("precipitation", []),
        "Wind_Speed (m/s)":        d1h.get("windspeed", []),
        "Wind_Direction (°)":      d1h.get("winddirection", []),
    })
    
    return df

def display_forecast(df):
    """
    Prints the weather forecast as a formatted table in the terminal.
    """
    print("=" * 80)
    print(f"  7-Day Weather Forecast for {LOCATION_NAME}")
    print(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 80)

    print(tabulate(
        df,
        headers="keys",
        tablefmt="rounded_outline",
        showindex=False,
        floatfmt=".2f"
    ))

def save_csv(df):
    """
    Saves the forecast DataFrame to a CSV file.
    """
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"\n Forecast saved to '{OUTPUT_CSV}'")

def main():
    """
    Main function that runs all sections in order.
    """
    url  = build_url()
    data = fetchForecast_url(url)
    df   = parse_forecast(data)
    display_forecast(df)
    save_csv(df)

    
if __name__ == "__main__":
    main()
