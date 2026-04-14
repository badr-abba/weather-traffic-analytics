import requests
import pandas as pd
import schedule
import time
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY") 

def collect_weather():
    cities = ["Casablanca", "Paris", "New York", "Tokyo", "Cairo"]
    
    if not os.path.exists('data'):
        os.makedirs('data')
    
    for city in cities:
        URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(URL)
        if response.status_code == 200:
            data = response.json()
            weather_data = {
            "datetime": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "ville": data["name"],
            "température": data["main"]["temp"],
            "humidité": data["main"]["humidity"],
            "description": data["weather"][0]["description"]
            }
            df = pd.DataFrame([weather_data])
            df.to_csv("data/meteo_automatique.csv", mode='a', index=False, header=not pd.io.common.file_exists("data/meteo_automatique.csv"))
            print("Données enregistrées à", weather_data["datetime"])
        else:
            print("Erreur pour", city, response.status_code)

schedule.every().minute.do(collect_weather)
print("Lancement de la collecte horaire...")

while True:
    schedule.run_pending()
    time.sleep(1)