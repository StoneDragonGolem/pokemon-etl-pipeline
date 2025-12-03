import json
import pandas as pd

def transform():
    # Rohdaten aus der JSON-Datei laden
    with open("data/raw_data.json") as f:
        data = json.load(f)

    # JSON -> DataFrame
    df = pd.json_normalize(data)

    # Nur ein paar interessante Spalten behalten
    df = df[["id", "name", "base_experience", "height", "weight"]]

    # Namen schöner schreiben
    df["name"] = df["name"].str.capitalize()

    print(df)
    return df

if __name__ == "__main__":
    transform()
