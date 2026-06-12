import requests
from dotenv import load_dotenv
import os
from pprint import pprint

load_dotenv()


def get_current_weather(city="Grodno"):

    request_url = f'https://api.openweathermap.org/data/2.5/weather?appid={os.getenv("API_KEY")}&q={city}&units=metric'

    weather_data = requests.get(request_url).json()

    return weather_data

if __name__ == "__main__":
    pprint('\n *** Get Current Weather Conditions ***\n')

    city = input('\n Please enter a city name: \n')

    if not bool(city.strip()):
        city = 'Minsk'

    weather_data = get_current_weather(city)

    pprint(weather_data)