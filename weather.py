import requests
import os
from dotenv import load_dotenv
from random import randint

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    
    data = response.json()

    if response.status_code != 200:
        return None

    else:
        city_name = (data["name"])
        temperature = (data["main"]["temp"])
        description = (data["weather"][0]["description"])


        value = randint(0,2)


        if city_name == "None":
            return None

        if value == 1:
            message = f"It is currently {temperature}°C in {city_name} and you can expect {description}"

            return message
        
        elif value == 2:
            message = f"The temperature in {city_name} is {temperature}°C. Current conditions: {description}"

            return message        

        elif value == 0:
            message = f"{city_name}: {temperature}°C | {description.capitalize()}"

            return message        


        #return {"city" : city_name, "temperature": temperature, "description" : description}
