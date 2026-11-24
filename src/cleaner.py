import numpy as np
import pandas as pd

data = pd.read_csv("data/valid_complaints.csv", parse_dates=["date_incident", "date_filed"])
data = data.drop_duplicates("odi_number")
data["manufacturer"] = data["manufacturer"].str.strip().str.upper()
data["components"] = data["components"].str.strip().str.upper()
data["summary"] = data["summary"].fillna("No summary")
data["days_to_file"] = (data["date_filed"] - data["date_incident"]).dt.days
data["serious_event"] = np.where((data["crash"] == True) | (data["fire"] == True) | (data["injuries"] > 0) | (data["deaths"] > 0), 1, 0)
data["component_count"] = data["components"].str.count(",") + 1
data = data[(data["date_filed"].notna()) & (data["injuries"] >= 0) & (data["deaths"] >= 0)]
data.to_csv("data/clean_complaints.csv", index=False)
print("data cleaned:", len(data))
