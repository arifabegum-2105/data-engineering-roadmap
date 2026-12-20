# Day 3: cleaning a DataFrame (the Transform step of ETL)
import pandas as pd

df = pd.DataFrame({
    "city": ["Salem", "Hosur", "Salem", "Chennai"],
    "temp": [29.5, None, 29.5, 33.0],
    "humidity": ["60", "55", "60", "70"],
})

# First find the problems
print(df.isnull().sum())          # missing values per column
print(df.duplicated().sum())      # number of duplicate rows

# Then fix them
df = df.drop_duplicates()
df["temp"] = df["temp"].fillna(df["temp"].mean())    # 31.25 for Hosur
df["humidity"] = df["humidity"].astype(int)          # text to numbers
df = df.rename(columns={"temp": "temperature"})

print(df)
