import os
import requests
from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("API_KEY")
base_url = os.getenv("BASE_URL")

user_input = input("Enter a city name: ")


full_url = f"{base_url}?q={user_input}&appid={api_key}&units=metric"

weather_data = requests.get(full_url)

if weather_data.json()['cod'] == '404':
    print("City not found. Please check the name and try again.")
else:
    weather = weather_data.json()['weather'][0]['main']
    temp = weather_data.json()['main']['temp']
    country = weather_data.json()['sys']['country']
    wind = weather_data.json()['wind']['speed']

    print(f"The weather in {user_input} is {weather} with a temperature of {temp}°C and the wind speed is {wind} m/s.")
