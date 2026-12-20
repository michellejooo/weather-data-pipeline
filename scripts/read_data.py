
# =====================================
# WEATHER DATA ANALYSIS
# =====================================

# 1. Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# 2. Read Dataset
df = pd.read_csv("weather.csv", skiprows=3)

print("=== FIRST 5 ROWS ===")
print(df.head())


# 3. Dataset Information
print("\n=== DATA INFORMATION ===")
print(df.info())

print("\n=== DATASET SHAPE ===")
print(df.shape)


# 4. Data Exploration
print("\n=== MISSING VALUES ===")
print(df.isnull().sum())

print("\n=== DUPLICATE DATA ===")
print(df.duplicated().sum())

print("\n=== TEMPERATURE STATISTICS ===")
print(df["temperature_2m (°C)"].describe())


# 5. Data Cleaning
df["time"] = pd.to_datetime(df["time"])

print("\n=== DATA TYPES AFTER CLEANING ===")
print(df.dtypes)


# 6. Data Visualization

# Line Chart
plt.figure(figsize=(12, 5))

plt.plot(
    df["time"],
    df["temperature_2m (°C)"]
)

plt.title("Hourly Temperature in Berlin")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.grid()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Histogram
plt.figure(figsize=(10, 5))

plt.hist(
    df["temperature_2m (°C)"],
    bins=20
)

plt.title("Temperature Distribution")
plt.xlabel("Temperature (°C)")
plt.ylabel("Frequency")
plt.grid()
plt.tight_layout()
plt.show()


# Boxplot
plt.figure(figsize=(8, 5))

sns.boxplot(
    y=df["temperature_2m (°C)"]
)

plt.title("Temperature Boxplot")
plt.ylabel("Temperature (°C)")
plt.tight_layout()
plt.show()
