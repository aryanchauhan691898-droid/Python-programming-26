import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
categories = ["Electronics", "Clothing", "Grocery", "Furniture"]

rows = []
for cat in categories:
    for m in months:
        ad = np.random.randint(1000, 5000)
        sales = ad * np.random.uniform(2.0, 3.5) + np.random.randint(500, 3000)
        units = int(sales / np.random.randint(100, 300))
        profit = sales * np.random.uniform(0.1, 0.25)
        rows.append([m, cat, ad, round(sales, 2), units, round(profit, 2)])

pd.DataFrame(rows, columns=["Month", "Category", "AdSpend", "Sales", "Units", "Profit"]).to_csv("sales_data.csv", index=False)

df = pd.read_csv("sales_data.csv")

print(df.head())
print("\nShape:", df.shape)
df.info()
print("\n", df.describe())
print("\nMissing values:\n", df.isnull().sum())

monthly_sales = df.groupby("Month", sort=False)["Sales"].sum()
plt.figure(figsize=(8, 5))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o", color="blue", label="Total Sales")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)
plt.show()

category_sales = df.groupby("Category")["Sales"].sum()
plt.figure(figsize=(8, 5))
plt.bar(category_sales.index, category_sales.values, color=["skyblue", "orange", "green", "red"], label="Sales")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.legend()
plt.show()

plt.figure(figsize=(8, 5))
plt.scatter(df["AdSpend"], df["Sales"], color="purple", alpha=0.7, label="Data points")
plt.title("Ad Spend vs Sales")
plt.xlabel("Ad Spend")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)
plt.show()

corr = df[["AdSpend", "Sales", "Units", "Profit"]].corr()
print("\nCorrelation matrix:\n", corr)

plt.figure(figsize=(7, 5))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Correlation Heatmap")
plt.show()
