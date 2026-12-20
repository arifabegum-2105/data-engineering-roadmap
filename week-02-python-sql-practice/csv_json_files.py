# Day 4: file handling with CSV and JSON
import csv
import json

# Write a CSV (first row is the header)
with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "marks"])
    writer.writerow(["a", 98])
    writer.writerow(["b", 90])
    writer.writerow(["c", 80])

# Read it back: DictReader gives each row as a dict, and values are text
try:
    with open("students.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if int(row["marks"]) > 90:
                print(row["name"], row["marks"])    # a 98
except FileNotFoundError:
    print("file missing")

# JSON: save a dict and load it back
data = {"city": "Salem", "main": {"temp": 29.5, "humidity": 60}}

with open("weather.json", "w") as f:
    json.dump(data, f)

with open("weather.json", "r") as f:
    loaded = json.load(f)

print(loaded["main"]["temp"])                       # 29.5
