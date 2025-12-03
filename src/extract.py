import requests
import json
import os

def extract():
    # data Ordner erstellen
    os.makedirs("data", exist_ok=True)

    pokemon_ids = range(1, 11)
    results = []

    for pid in pokemon_ids:
        url = f"https://pokeapi.co/api/v2/pokemon/{pid}"
        response = requests.get(url)
        results.append(response.json())

    with open("data/raw_data.json", "w") as f:
        json.dump(results, f, indent=4)

    print("Daten extrahiert!")

if __name__ == "__main__":
    extract()

