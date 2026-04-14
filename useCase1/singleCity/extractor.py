import requests
import pandas as pd
from datetime import datetime
import time
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")
CITY = "Casablanca"
URL = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

if not os.path.exists('data'):
    os.makedirs('data')

response = requests.get(URL)
while True :
    if response.status_code == 200:
        data = response.json()
        print("Données reçues avec succès !")
        weather_data = {
        "ville": data["name"],
        "température": data["main"]["temp"],
        "temp_min": data["main"]["temp_min"],
        "temp_max": data["main"]["temp_max"],
        "pression": data["main"]["pressure"],
        "humidité": data["main"]["humidity"],
        "description": data["weather"][0]["description"],
        "vent_vitesse": data["wind"]["speed"]
        }
        print(weather_data)

        df = pd.DataFrame([weather_data])
        date = datetime.now().strftime("%Y%m%d-%H%M")
        df.to_csv(f"data/meteo_casablanca_{date}.csv", index=False)
        print("Fichier CSV créé avec succès.")
        time.sleep(60)
    else:
        print("Erreur lors de la récupération des données", response.status_code)


