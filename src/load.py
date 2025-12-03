import sqlite3
from transform import transform

def load():
    df = transform()  # transformieren und DataFrame bekommen

    # Mit SQLite verbinden (Datei wird automatisch erstellt)
    conn = sqlite3.connect("database.db")

    # DataFrame in Tabelle schreiben
    df.to_sql("pokemon", conn, if_exists="replace", index=False)

    conn.close()
    print("Daten erfolgreich in database.db geladen!")

if __name__ == "__main__":
    load()
