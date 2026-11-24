import pandas as pd
import requests

URL = "https://api.nhtsa.gov/complaints/complaintsByVehicle"
make = "Honda"
model = "Civic"
year = 2018
limit = 250

try:
    response = requests.get(URL, params={"make": make, "model": model, "modelYear": year}, timeout=30)
    response.raise_for_status()
except requests.RequestException as error:
    print("api error:", error)
    raise SystemExit

rows = []
for item in response.json()["results"]:
    product = item["products"][0]
    rows.append({"odi_number": item["odiNumber"],
                "manufacturer": item["manufacturer"],
                "crash": item["crash"],
                "fire": item["fire"],
                "injuries": item["numberOfInjuries"],
                "deaths": item["numberOfDeaths"],
                "date_incident": item["dateOfIncident"],
                "date_filed": item["dateComplaintFiled"],
                "vin": item["vin"],
                "components": item["components"],
                "summary": item["summary"],
                "product_year": product["productYear"],
                "product_make": product["productMake"],
                "product_model": product["productModel"]})

if len(rows) < 200:
    print("Only got ", len(rows), "complaints")
    raise SystemExit

pd.DataFrame(rows).to_csv("data/raw_data.csv", index=False)
print("collected:", len(rows))
