# Weather Data Pipeline & Analytics

## Project Overview

Weather Data Pipeline & Analytics is a beginner-level Data Engineering project that processes hourly weather data using Python, Pandas, and MySQL.

This project implements an ETL (Extract, Transform, Load) pipeline to extract raw weather data from CSV files, clean and transform the data, store the processed data in a MySQL database, and perform SQL-based analysis and visualization.

## Background

Raw weather data is not always ready for direct analysis. It needs to be processed to ensure data consistency, quality, and structured storage.

This project demonstrates how a simple data pipeline can transform raw weather data into structured information that can be used for further analysis.

## Objectives

- Build a basic ETL pipeline using Python.
- Perform data cleaning and transformation.
- Store processed data in MySQL.
- Perform data analysis using SQL.
- Visualize temperature trends using Matplotlib.

## Dataset Description

The dataset contains hourly temperature observations.

| Attribute | Description |
|---|---|
| time | Observation timestamp |
| temperature_2m (°C) | Temperature in Celsius |

- Format: CSV
- Total records: 360
- Data frequency: Hourly

## Tech Stack

- Python
- Pandas
- MySQL
- SQL
- Matplotlib
- Git & GitHub

## Data Pipeline Architecture

Raw CSV Data → Extract → Transform → Load to MySQL → SQL Analysis → Data Visualization

## Project Workflow

### 1. Extract
Read raw weather data from a CSV file using Pandas.

### 2. Transform
- Rename columns.
- Convert timestamp and temperature data types.
- Handle missing values.
- Remove duplicate timestamps.
- Extract date and hour columns.
- Sort records by timestamp.

### 3. Load
Load the cleaned dataset into a MySQL database named `weather_db`, inside the `weather` table.

### 4. SQL Analysis
Perform data analysis using SQL queries, including:
- Average temperature.
- Highest temperature.
- Lowest temperature.
- Total number of records.
- Daily average temperature.
- Average temperature by hour.

### 5. Visualization
Create temperature visualizations using Matplotlib:
- Hourly Temperature Changes.
- Daily Average Temperature.

## Expected Outputs

- Cleaned weather dataset.
- MySQL database containing processed weather records.
- SQL analysis results.
- Hourly temperature visualization.
- Daily average temperature visualization.

## Key Learning Outcomes

Through this project, I learned how to build a basic ETL pipeline, process structured data using Python, integrate Python with MySQL, perform SQL analysis, and visualize time-series data.

## Future Improvements

- Automate the ETL pipeline.
- Implement data quality validation.
- Integrate Apache Airflow for workflow orchestration.
- Develop an interactive analytics dashboard.
