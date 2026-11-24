import sqlite3
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

connection = sqlite3.connect("data/output.db")
data = pd.read_sql("SELECT * FROM complaints", connection, parse_dates=["date_incident", "date_filed"])
connection.close()



print(data.shape)
print(data.dtypes)
print(data[["injuries", "deaths", "days_to_file", "component_count"]].describe())
print(data.groupby("manufacturer")["serious_event"].agg(["count", "sum", "mean"]))

components = data.assign(component=data["components"].str.split(",")).explode("component")
components["component"].value_counts().head(10).sort_values().plot(kind="barh", title="Top complaint components")
plt.xlabel("Complaints")
plt.tight_layout()
plt.savefig("figures/top_components.png")
plt.close()

data.groupby(data["date_filed"].dt.to_period("M")).size().plot(kind="line", marker="o", title="Complaints by month")
plt.xlabel("Month")
plt.ylabel("Complaints")
plt.tight_layout()
plt.savefig("figures/complaints_by_month.png")
plt.close()

data[["crash", "fire", "serious_event"]].sum().plot(kind="bar", title="Safety events")
plt.ylabel("Complaints")
plt.tight_layout()
plt.savefig("figures/safety_events.png")
plt.close()

pd.pivot_table(components, index="component", columns="crash", values="odi_number", aggfunc="count", fill_value=0).to_csv("figures/component_by_crash_pivot.csv")
