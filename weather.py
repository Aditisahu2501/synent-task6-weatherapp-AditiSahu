# Task 6: Weather App
# Synent Technologies Internship

import requests

def get_weather(city):

    url = f"https://wttr.in/{city}?format=j1"

    try:
        response = requests.get(url)
        data = response.json()

        current = data["current_condition"][0]

        temperature = current["temp_C"]
        humidity = current["humidity"]
        description = current["weatherDesc"][0]["value"]

        print("\n" + "=" * 35)
        print(f"Weather Report for {city.title()}")
        print("=" * 35)
        print(f"Temperature : {temperature}°C")
        print(f"Humidity    : {humidity}%")
        print(f"Condition   : {description}")

    except:
        print("\nUnable to fetch weather data.")

def main():

    print("=" * 35)
    print("      WEATHER APPLICATION")
    print("=" * 35)

    while True:

        city = input("\nEnter city name (or type 'exit'): ").strip()

        if city.lower() == "exit":
            print("\nThank you for using Weather App.")
            break

        if city == "":
            print("City name cannot be empty.")

        else:
            get_weather(city)

if __name__ == "__main__":
    main()