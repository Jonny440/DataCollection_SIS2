import pandas as pd
import pandera.pandas as pa
from pandera import Check

schema = pa.DataFrameSchema({
    "odi_number": pa.Column(int, Check.ge(1), nullable=False, unique=True),
    "manufacturer": pa.Column(str, Check.str_length(min_value=2), nullable=False),
    "crash": pa.Column(bool, nullable=False),
    "fire": pa.Column(bool, nullable=False),
    "injuries": pa.Column(int, Check.ge(0), nullable=False),
    "deaths": pa.Column(int, Check.ge(0), nullable=False),
    "date_incident": pa.Column("datetime64[ns]", Check.le(pd.Timestamp.today()), nullable=True),
    "date_filed": pa.Column("datetime64[ns]", Check.le(pd.Timestamp.today()), nullable=False),
    "components": pa.Column(str, Check.str_length(min_value=1), nullable=False),
}, strict=False, coerce=True)

data = pd.read_csv("data/raw_data.csv").fillna("")
for column in ["odi_number", "injuries", "deaths"]:
    data[column] = pd.to_numeric(data[column], errors="coerce")
for column in ["crash", "fire"]:
    data[column] = data[column].astype(str).str.lower().map({"true": True, "false": False})
for column in ["date_incident", "date_filed"]:
    data[column] = pd.to_datetime(data[column], errors="coerce")

print(data.head(1))

tests = data.head(3).copy()
tests.loc[tests.index[0], "injuries"] = -1
tests.loc[tests.index[0], "odi_number"] = 999999999
tests.loc[tests.index[1], "manufacturer"] = ""
tests.loc[tests.index[2], "odi_number"] = 999999999

try:
    schema.validate(pd.concat([data, tests], ignore_index=True), lazy=True)
    invalid = tests.iloc[0:0]
except pa.errors.SchemaErrors:
    invalid = tests

data.to_csv("data/valid_complaints.csv", index=False)
invalid.to_csv("data/invalid_validation_tests.csv", index=False)
print("valid records:", len(data))
print("invalid records:", len(invalid))
