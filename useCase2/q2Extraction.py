import pandas as pd
from q1Connection import get_engine

query = """
SELECT tb.date, tb.ligne, tb.arret, tb.nombre_passagers,
       m.temperature, m.pluie, m.vent, m.description
FROM trafic_bus tb
JOIN meteo m ON tb.date = m.date
ORDER BY tb.date, tb.ligne;
"""

def extract_data():
    engine = get_engine()
    if engine:
        df = pd.read_sql(query, engine)
        print(df.head())
        return df
    else:
        print("Impossible d'extraire les données")
        return None

if __name__ == "__main__":
    extract_data()