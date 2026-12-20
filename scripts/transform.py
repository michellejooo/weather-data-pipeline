
import pandas as pd

# ==================================
# 1. READ RAW DATA
# ==================================

df = pd.read_csv("weather.csv", skiprows=3)

print("Original Dataset:")
print(df.head())


# ==================================
# 2. RENAME COLUMNS
# ==================================

df = df.rename(columns={
    "temperature_2m (°C)": "temperature"
})


# ==================================
# 3. CONVERT DATA TYPES
# ==================================

df["time"] = pd.to_datetime(df["time"], errors="coerce")

df["temperature"] = pd.to_numeric(
    df["temperature"], errors="coerce"
)


# ==================================
# 4. HANDLE MISSING VALUES
# ==================================

df = df.dropna(subset=["time", "temperature"])


# ==================================
# 5. REMOVE DUPLICATES
# ==================================

df = df.drop_duplicates(subset=["time"])


# ==================================
# 6. CREATE NEW COLUMNS
# ==================================

df["date"] = df["time"].dt.date
df["hour"] = df["time"].dt.hour


# ==================================
# 7. SORT DATA
# ==================================

df = df.sort_values(by="time")


# ==================================
# 8. CHECK TRANSFORMED DATA
# ==================================

print("\nTransformed Dataset:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())


# ==================================
# 9. SAVE CLEANED DATA
# ==================================

df.to_csv("weather_cleaned.csv", index=False)

print("\nCleaned data successfully saved!")
