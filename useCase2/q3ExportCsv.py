from q2Extraction import extract_data

def export_csv():
    df = extract_data()
    if df is not None:
        df.to_csv("trafic_meteo.csv", index=False)
        print("Export réussi vers trafic_meteo.csv")


if __name__ == "__main__":
    export_csv()
