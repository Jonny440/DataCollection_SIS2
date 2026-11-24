import json
import pandas as pd
from kafka import KafkaProducer

data = pd.read_csv("data/raw_data.csv").fillna("")
producer = KafkaProducer(bootstrap_servers="localhost:9092", value_serializer=lambda row: json.dumps(row).encode("utf-8"))
sent = 0

try:
    for row in data.to_dict("records"):
        producer.send("vehicle-complaints", row).get(timeout=20)
        sent += 1
    producer.flush()
except Exception as error:
    print("Kafka error:", error)
finally:
    producer.close()

print("Published:", sent)
