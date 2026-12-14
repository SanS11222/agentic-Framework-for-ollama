import asyncio
from datetime import datetime
from tavily import TavilyClient
from Credentials_Example import TAVILY_API_KEY
import requests
# weather code decoder 
def weather_code_decoder(weather_code:int):
    if weather_code == 0:
        return "clear sky"
    elif weather_code == 1 or weather_code == 2 or weather_code == 3:
        return "Mainly clear, partly cloudy, and overcast"
    elif weather_code == 45 or weather_code == 48:
            return "Fog and depositing rime fog"
    elif weather_code == 51 or weather_code == 53 or weather_code == 55:
        return "Drizzle: Light, moderate, and dense intensity"
    elif weather_code == 56 or weather_code == 57:
        return "Freezing Drizzle: Light and dense intensity"
    elif weather_code == 61 or weather_code == 63 or weather_code == 65:
        return "Rain: Slight, moderate, and heavy intensity"
    elif weather_code == 66 or weather_code == 67:
        return "Freezing Rain: Light and heavy intensity"
    elif weather_code == 71 or weather_code == 73 or weather_code == 75:
        return "Snow fall: Slight, moderate, and heavy intensity"
    elif weather_code == 77:
        return "snow grain"
    elif weather_code == 80 or weather_code == 81 or weather_code == 82:
        return "Rain showers: Slight, moderate, and violent"
    elif weather_code == 85 or weather_code == 86:
        return "Snow showers: Slight and heavy"
    elif weather_code == 95:
        return "Thunderstorm: Slight or moderate"
    elif weather_code == 96 or weather_code == 99:
        return "Thunderstorm with slight and heavy hail"
    
    
    
#Tool to fetch weather related stuff   
    

def get_city_status(city_Name:str):
    '''Gives the current weather,time,date in given city'''
    result = {}
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    geo_param = {"name": city_Name, "count":1}
    geo_res = requests.get(geo_url, params=geo_param).json()
    if "results" in geo_res:
        lat = geo_res["results"][0]["latitude"]
        long = geo_res['results'][0]["longitude"]
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_param = {
            "latitude" : lat,
            "longitude": long,
            "current": "temperature_2m,wind_speed_10m,is_day,weather_code",
            "timezone": "auto"
        }
        weather_res = requests.get(weather_url,weather_param).json()
        if weather_res != None:
            temp = weather_res["current"]["temperature_2m"]
            wind_speed = weather_res["current"]["wind_speed_10m"]
            day_code = weather_res["current"]["is_day"]
            time = weather_res["current"]["time"]
            Weather_code = weather_res["current"]["weather_code"]
            weather = weather_code_decoder(Weather_code)
            if day_code == 0:
                day = "Night"
            elif day_code == 1:
                day = "Day"
            else:
                return "invalid day_code"
            return f"At the current time and date of {time} in {city_Name} the current weather is {weather}\n with an avg temp of {temp}'C and wind speeds reaching a max of {wind_speed}km/h.\n currently its {day}"


#Tavily Tool
tavily_client = TavilyClient(api_key=TAVILY_API_KEY)
def get_latest_info(query:str):
    "Search the internet to get latest info about users query only if you dont know about it"
    response = tavily_client.search(query)
    return response["results"][0]["content"]

