import schedule
import time
import os
from datetime import datetime
from q2Extraction import extract_data

if not os.path.exists('data'):
    os.makedirs('data')

def job():
    df = extract_data()
    if df is not None:
        filename = f"data/trafic_meteo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        df.to_csv(filename, index=False)
        print(f"Données exportées dans {filename}")

if __name__ == "__main__":
    schedule.every().minute.do(job)
    print("Extraction planifiée toutes les minutes...")

    while True:
        schedule.run_pending()
        time.sleep(1)