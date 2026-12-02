
import pandas as pd
import numpy as np

data = {
    'Name': ['Arjun', 'Rahul', 'Sneha', 'Amit', 'Rahul', 'Priya'],
    'Marks': [85, 90, np.nan, 75, 90, 88],
    'City': ['Pune', 'Mumbai', 'Pune', 'Delhi', 'Mumbai', None],
    'Age': [18, 19, 18, 20, 19, 18]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())


print("\nMissing Values:")
print(df.isnull().sum())

df['Marks'] = df['Marks'].fillna(df['Marks'].mean())

df['City'] = df['City'].fillna('Unknown')

print("\nAfter Filling Missing Values:")
print(df)

print("\nDuplicate Rows:")
print(df.duplicated())

df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

df = df.drop('Age', axis=1)

print("\nAfter Removing Age Column:")
print(df)

result = df.loc[df['Marks'] > 80]

print("\nStudents Scoring Above 80:")
print(result)

print("\nFinal Cleaned Data:")
print(df)
