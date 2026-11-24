import json
import pandas as pd
from kafka import KafkaConsumer

expected = len(pd.read_csv("data/raw_data.csv"))
consumer = KafkaConsumer("vehicle-complaints", bootstrap_servers="localhost:9092", auto_offset_reset="earliest", group_id="vehicle-complaints-pipeline", value_deserializer=lambda value: json.loads(value.decode("utf-8")), consumer_timeout_ms=30000)
rows = []

try:
    for message in consumer:
        rows.append(message.value)
        if len(rows) == expected:
            break
finally:
    consumer.close()

if len(rows) != expected:
    print("Expected", expected, "but received", len(rows))
    raise SystemExit

pd.DataFrame(rows).to_csv("data/consumed_complaints.csv", index=False)
print("Consumed:", len(rows))
