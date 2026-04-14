import requests
import pandas as pd
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

if not os.path.exists('data'):
    os.makedirs('data')

cities = ["Casablanca", "Paris", "New York", "Tokyo", "Cairo"]
all_data = []

for city in cities:
    url =f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    r = requests.get(url)
    if r.status_code == 200:
        d = r.json()
        all_data.append({
        "ville": d["name"],
        "température": d["main"]["temp"],
        "humidité": d["main"]["humidity"],
        "description": d["weather"][0]["description"]
        })

df_all = pd.DataFrame(all_data)
df_all.to_csv("data/meteo_villes.csv", index=False)