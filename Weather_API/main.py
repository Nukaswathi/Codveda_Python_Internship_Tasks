import requests

API_KEY = API_KEY = "d275cdfa2f3b5f75a9db28341a20138a"  # Replace with your OpenWeatherMap API key
BASE_URL = BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
def get_weather(city):
    try:
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        data = response.json()

        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]

        print(f"\nWeather in {city.capitalize()}:")
        print(f"Temperature: {temp}°C")
        print(f"Condition: {weather}")
        print(f"Humidity: {humidity}%")

    except requests.exceptions.RequestException:
        print("Error: Could not retrieve weather data.")
    except KeyError:
        print("Error: Invalid city name or data format.")

if __name__ == "__main__":
    city_name = input("Enter city name: ")
    get_weather(city_name)
