from dotenv import load_dotenv
from pprint import pprint
import os
import requests


load_dotenv()


def get_current_weather(city='Hyderabad'):
    request_url = f'https://api.openweathermap.org/data/2.5/weather?appid={os.getenv('API_KEYS')}&q={city}&units=imperial'

    weather_data = requests.get(request_url).json()

    return weather_data


if __name__ == '__main__':
    print("\n*** Get current weather conditions ***\n")
    city = input("\nPlease enter a city name: ")

    # check for empty strings or string with only spaces

    if not bool(city.strip()):
        city = "Hyderabad"

    weather_data = get_current_weather(city)
    print(weather_data)
