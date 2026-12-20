# Day 5: pandas filter and groupby (the pandas versions of WHERE and GROUP BY)
import pandas as pd

df = pd.DataFrame({
    "name": ["a", "b", "c", "d"],
    "dept": ["CS", "CS", "DS", "DS"],
    "marks": [90, 94, 85, 70],
})

print(df[df["marks"] > 80])                                    # marks above 80
print(df[(df["dept"] == "CS") & (df["marks"] > 90)])           # each condition in brackets
print(df[["name", "marks"]])                                   # pick columns
print(df.groupby("dept")["marks"].mean())                      # CS 92.0, DS 77.5
print(df.groupby("dept")["marks"].agg(["count", "mean", "max"]))
