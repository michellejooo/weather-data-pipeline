
import pandas as pd
import matplotlib.pyplot as plt

# 1. Read cleaned data
df = pd.read_csv("weather_cleaned.csv")

# Convert time to datetime
df["time"] = pd.to_datetime(df["time"])

# ==================================
# GRAPH 1: HOURLY TEMPERATURE
# ==================================

plt.figure(figsize=(12, 5))

plt.plot(
    df["time"],
    df["temperature"],
    marker="o",
    markersize=3,
    label="Temperature"
)

plt.title("Hourly Temperature Changes")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("hourly_temperature.png")
plt.show()


# ==================================
# GRAPH 2: DAILY AVERAGE TEMPERATURE
# ==================================

daily_avg = df.groupby("date")["temperature"].mean()

plt.figure(figsize=(12, 5))

plt.plot(
    daily_avg.index,
    daily_avg.values,
    marker="o",
    label="Daily Average"
)

plt.title("Daily Average Temperature")
plt.xlabel("Date")
plt.ylabel("Average Temperature (°C)")
plt.xticks(rotation=45)
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("daily_average_temperature.png")
plt.show()

print("Visualization completed!")
