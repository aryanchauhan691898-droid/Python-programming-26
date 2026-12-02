
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("C:/Users/arjun/Downloads/assiment/assgnment 7/sales_data.csv")

# Set the month order
month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# 1. LINE PLOT - Monthly Sales Trend
monthly_sales = df.groupby("Month")["Sales"].sum()
monthly_sales = monthly_sales.reindex(month_order).dropna()

plt.figure(figsize=(10, 5))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid(True)
plt.show()


# 2. BAR PLOT - Sales by Category
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))
plt.bar(category_sales.index, category_sales.values)
plt.title("Sales Comparison by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 3. SCATTER PLOT - Advertising Spend vs Sales
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="AdSpend", y="Sales", hue="Category")
plt.title("Advertising Spend vs Sales")
plt.xlabel("Advertising Spend")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()


# 4. HEATMAP - Correlation Between Numerical Variables
numeric_data = df[["AdSpend", "Sales", "Units", "Profit"]]
correlation = numeric_data.corr()

plt.figure(figsize=(8, 5))
sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Sales Dataset Correlation Heatmap")
plt.tight_layout()
plt.show()
