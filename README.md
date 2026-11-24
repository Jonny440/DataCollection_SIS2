# Vehicle Safety Complaints Pipeline

Student: Zhanibek Batyrbekov  
Course: Data Collection and Preparation

This project downloads public NHTSA vehicle-safety complaints, sends each complaint through a real Apache Kafka topic, validates it with Pandera, cleans it with pandas and NumPy, stores it in SQLite, and creates three EDA charts.

## Project layout

```text
main.py            -> coordinates the full pipeline
src/               -> collection, Kafka, validation, cleaning, loading, and analysis scripts
data/raw_data.csv  -> collected NHTSA complaint records
data/output.db     -> SQLite output database
figures/           -> three plots and the component-by-crash pivot table
docs/              -> data dictionary
report/            -> final project report PDF
```

## Setup

1. Create and activate a virtual environment.

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Start the real Kafka broker.

   ```bash
   docker compose up -d
   ```

3. Run the complete pipeline from the repository root.

   ```bash
   python main.py
   ```

The output should report collection, publication, consumption, valid/invalid validation results, cleaning, and two database loads. The second database load must say `Inserted this run: 0`; that demonstrates idempotency.
