# Program Name: Assignment5.py
# Course: IT3883 / Section 01
# Student Name: Jordon James
# Assignment Number: 5
# Due Date: 11/16/2025
# Purpose: This program reads daily temperature data from an input file,
#          stores it in an SQLite database, and calculates the average
#          temperature for Sunday and Thursday.
# Resources: Python SQLite documentation, class notes.

import sqlite3

# ---------------------------
# Create / Connect to Database
# ---------------------------
conn = sqlite3.connect("temperatures.db")
cursor = conn.cursor()

# ---------------------------
# Create Table
# ---------------------------
cursor.execute("""
    CREATE TABLE IF NOT EXISTS TemperatureData (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Day_Of_Week TEXT,
        Temperature_Value REAL
    )
""")

conn.commit()

# ---------------------------
# Read Input File and Insert Data
# ---------------------------
input_file = "Assignment5input (1).txt"

with open(input_file, "r") as file:
    for line in file:
        parts = line.strip().split()
        if len(parts) == 2:
            day = parts[0]
            temperature = float(parts[1])

            cursor.execute("""
                INSERT INTO TemperatureData (Day_Of_Week, Temperature_Value)
                VALUES (?, ?)
            """, (day, temperature))

conn.commit()

# ---------------------------
# Compute Average Temperature for Sunday
# ---------------------------
cursor.execute("""
    SELECT AVG(Temperature_Value)
    FROM TemperatureData
    WHERE Day_Of_Week = 'Sunday'
""")
avg_sunday = cursor.fetchone()[0]

# ---------------------------
# Compute Average Temperature for Thursday
# ---------------------------
cursor.execute("""
    SELECT AVG(Temperature_Value)
    FROM TemperatureData
    WHERE Day_Of_Week = 'Thursday'
""")
avg_thursday = cursor.fetchone()[0]

# ---------------------------
# Print Results
# ---------------------------
print("Average Temperature for Sunday: ", round(avg_sunday, 2))
print("Average Temperature for Thursday:", round(avg_thursday, 2))

# Close database
conn.close()
