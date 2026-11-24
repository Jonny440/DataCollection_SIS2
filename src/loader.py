import sqlite3
import pandas as pd

data = pd.read_csv("data/clean_complaints.csv").fillna("")
connection = sqlite3.connect("data/output.db")
connection.execute("""
CREATE TABLE IF NOT EXISTS complaints (
odi_number INTEGER PRIMARY KEY, manufacturer TEXT, crash INTEGER, fire INTEGER,
injuries INTEGER, deaths INTEGER, date_incident TEXT, date_filed TEXT, vin TEXT,
components TEXT, summary TEXT, product_year INTEGER, product_make TEXT,
product_model TEXT, days_to_file INTEGER, serious_event INTEGER, component_count INTEGER)""")

try:
    connection.execute("ALTER TABLE complaints ADD COLUMN vin TEXT")
except sqlite3.OperationalError:
    pass


before = connection.execute("SELECT COUNT(*) FROM complaints").fetchone()[0]
columns = "odi_number, manufacturer, crash, fire, injuries, deaths, date_incident, date_filed, vin, components, summary, product_year, product_make, product_model, days_to_file, serious_event, component_count"
connection.executemany("INSERT OR IGNORE INTO complaints (" + columns + ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", data.itertuples(index=False, name=None))
connection.commit()
stored = connection.execute("SELECT COUNT(*) FROM complaints").fetchone()[0]
connection.close()
print("Inserted:", stored - before)
print("Stored:", stored)
