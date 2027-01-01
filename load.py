# Loads the April 2024 CSV into the "readings" table in PostgreSQL.
# It rebuilds the table from scratch each time, so it is safe to run again.
# Run it from the project folder with: python load.py

import pandas as pd
import psycopg

# 1. Read the CSV file
print("Reading the CSV...")
file_path = "data/raw/2024-04/2024_04_Abril_BicingNou_ESTACIONS.csv"
bikes = pd.read_csv(file_path, low_memory=False)

# 2. Drop the blank rows (they have no station_id)
bikes = bikes.dropna(subset=["station_id"])

# Makes a new table with better column names, whole numbers and proper formatted dates.
clean = pd.DataFrame()
clean["station_id"] = bikes["station_id"].astype(int)
clean["last_updated"] = pd.to_datetime(bikes["last_updated"], unit="s", utc=True)
clean["last_reported"] = pd.to_datetime(bikes["last_reported"], unit="s", utc=True)
clean["bikes_available"] = bikes["num_bikes_available"].astype(int)
clean["mechanical"] = bikes["num_bikes_available_types.mechanical"].astype(int)
clean["ebikes"] = bikes["num_bikes_available_types.ebike"].astype(int)
clean["docks_available"] = bikes["num_docks_available"].astype(int)
clean["status"] = bikes["status"]
clean["is_installed"] = bikes["is_installed"].astype(int)
clean["is_renting"] = bikes["is_renting"].astype(int)
clean["is_returning"] = bikes["is_returning"].astype(int)

print("Saving the new CSV...")
clean_path = "data/clean_readings.csv"
clean.to_csv(clean_path, index=False)


print("Loading into PostgreSQL...")
with psycopg.connect("dbname=bicing") as connection:
    connection.execute("DROP TABLE IF EXISTS readings")
    connection.execute(open("schema.sql").read())

    with connection.cursor() as cursor:
        with cursor.copy("COPY readings FROM STDIN WITH (FORMAT csv, HEADER)") as copy:
            copy.write(open(clean_path).read())

    # 6. Check that every clean row arrived
    rows_loaded = connection.execute("SELECT COUNT(*) FROM readings").fetchone()[0]
    assert rows_loaded == len(clean), "Some rows are missing!"

print("Done! Rows loaded:", rows_loaded)
