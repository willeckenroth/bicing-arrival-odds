import pandas as pd

# Show every column when printing.
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# Loads CSV file into a pandas dataframe.
file_path = "data/raw/2024-04/2024_04_Abril_BicingNou_ESTACIONS.csv"
bikes = pd.read_csv(file_path)

# Number of bikes and number of stations
number_of_rows = len(bikes)
number_of_stations = bikes["station_id"].nunique()

print("Number of rows:", number_of_rows)
print("Number of stations:", number_of_stations)

# What are the types of columns, and what type is each one?
print()
print("COLUMN TYPES")
print(bikes.dtypes)

# How many values are missing in each column?
print()
print("MISSING VALUES")
print(bikes.isna().sum())

# 5. What are the smallest and largest values in each number column?
number_columns = bikes.select_dtypes("number")

print()
print("SMALLEST VALUES")
print(number_columns.min())

print()
print("LARGEST VALUES")
print(number_columns.max())

# 6. When does the data start and end?
# The times are stored as seconds since 1 January 1970, in UTC.
first_time = pd.to_datetime(bikes["last_updated"].min(), unit="s", utc=True)
last_time = pd.to_datetime(bikes["last_updated"].max(), unit="s", utc=True)

print()
print("First reading (UTC):", first_time)
print("Last reading (UTC):", last_time)

# Checks for repeats
repeated = bikes.duplicated(subset=["station_id", "last_updated"])

print()
print("Repeated readings:", repeated.sum())

# All the station statuses and how often each status comes up.
print()
print("STATUS COUNTS")
print(bikes["status"].value_counts(dropna=False))
