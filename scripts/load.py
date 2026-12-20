
import pandas as pd
import mysql.connector

# 1. Read cleaned data
df = pd.read_csv("weather_cleaned.csv")

# 2. Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="weather_db"
)

cursor = connection.cursor()

# 3. Insert data into MySQL
query = """
INSERT INTO weather (time, temperature, date, hour)
VALUES (%s, %s, %s, %s)
"""

for _, row in df.iterrows():
    values = (
        pd.to_datetime(row["time"]).to_pydatetime(),
        float(row["temperature"]),
        pd.to_datetime(row["date"]).date(),
        int(row["hour"])
    )

    cursor.execute(query, values)

# 4. Save changes
connection.commit()

# 5. Check total records
cursor.execute("SELECT COUNT(*) FROM weather")
total = cursor.fetchone()[0]

print("Data successfully loaded!")
print("Total records:", total)

# 6. Close connection
cursor.close()
connection.close()
