Pokémon Data Engineering Pipeline (ETL-Projekt)

Dieses Projekt implementiert eine vollständige ETL-Pipeline mit Python.
Die Pipeline extrahiert Daten aus der öffentlichen Pokémon-API, transformiert die JSON-Rohdaten in ein Tabellenformat und lädt die Daten anschließend in eine SQLite-Datenbank.

Funktionen

Extract

Abrufen von Pokémon-Daten über die REST-API

Speichern der Rohdaten als JSON-Datei unter data/raw_data.json

Transform

Einlesen der JSON-Rohdaten

Normalisierung der Daten zu einem Pandas DataFrame

Auswahl relevanter Spalten (id, name, base_experience, height, weight)

Formatierung der Werte (z. B. Name großgeschrieben)

Load

Speichern der bereinigten Daten in einer SQLite-Datenbank

Automatisches Erstellen der Tabelle "pokemon" in database.db

Pipeline

pipeline.py führt Extract → Transform → Load automatisiert aus

Projektstruktur

data-engineering-project
├── data
│ └── raw_data.json
├── src
│ ├── extract.py
│ ├── transform.py
│ ├── load.py
│ └── pipeline.py
├── database.db
└── README.md

Technologien

Python 3.14

Requests

Pandas

SQLite

Visual Studio Code

ETL-Architektur

Pokémon API
|
v
extract.py
|
v
raw_data.json
|
v
transform.py
|
v
bereinigter DataFrame
|
v
load.py
|
v
SQLite database.db

Ausführen

Komplette Pipeline ausführen:
py src/pipeline.py

Einzelne Schritte ausführen:
py src/extract.py
py src/transform.py
py src/load.py

Beispielausgabe (Transform)

id, name, base_experience, height, weight
1, Bulbasaur, 64, 7, 69
2, Ivysaur, 142, 10, 130
...

Learnings

Arbeiten mit REST-APIs

Verarbeitung und Normalisierung von JSON-Daten

Aufbau und Ablauf einer ETL-Pipeline

Datenverarbeitung mit Pandas

Datenpersistenz mit SQLite

Strukturierung eines Python-Projekts


