import pandas as pd
import numpy as np

data = {
    "Name":  ["Amit", "Priya", "Rahul", "Sneha", "Priya", "Karan", "Neha", "Rohan", "Amit", "Pooja"],
    "Marks": [85, 92, np.nan, 78, 92, 66, np.nan, 88, 85, 74],
    "City":  ["Pune", "Mumbai", "Delhi", "Pune", "Mumbai", None, "Nashik", "Delhi", "Pune", "Nagpur"],
    "Age":   [20, 21, 22, np.nan, 21, 19, 20, 23, 20, 22],
}
pd.DataFrame(data).to_csv("students.csv", index=False)

df = pd.read_csv("students.csv")

print("First 5 rows:\n", df.head())
print("\nShape:", df.shape)
print("\nInfo:")
df.info()
print("\nStatistical summary:\n", df.describe())
print("\nMissing values per column:\n", df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())
print(df[df.duplicated()])
df = df.drop_duplicates().reset_index(drop=True)
print("\nAfter removing duplicates:\n", df)

df_dropped = df.dropna(subset=["City"])
print("\nAfter dropna() on City:\n", df_dropped)

df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Age"] = df["Age"].fillna(df["Age"].median())
df["City"] = df["City"].fillna(df["City"].mode()[0])
print("\nAfter fillna():\n", df)
print("\nMissing values now:\n", df.isnull().sum())

df_age_removed = df.drop(columns=["Age"])
print("\nAfter dropping 'Age' column:\n", df_age_removed)

print("\nStudents with Marks > 80:\n", df.loc[df["Marks"] > 80])
print("\nName and Marks of students from Pune:\n",
      df.loc[df["City"] == "Pune", ["Name", "Marks"]])
print("\nRows 0 to 3, columns Name & City:\n", df.loc[0:3, ["Name", "City"]])
print("\nMarks > 75 and City is Delhi or Pune:\n",
      df.loc[(df["Marks"] > 75) & (df["City"].isin(["Delhi", "Pune"]))])

df.to_csv("students_cleaned.csv", index=False)
print("\nCleaned data saved to students_cleaned.csv")
