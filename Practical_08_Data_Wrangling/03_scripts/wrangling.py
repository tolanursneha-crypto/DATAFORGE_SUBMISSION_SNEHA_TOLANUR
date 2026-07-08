# Placeholder wrangling script\nprint('Wrangling script ready')\n
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create output folder
os.makedirs("../05_outputs/charts", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("../01_data/processed/dataforge_cleaned.csv")

# Display basic information
print("Shape of Dataset:")
print(df.shape)

print("\nFirst 5 Rows:")
print(df.head())

print("\nSummary Statistics:")
print(df.describe())

# ----------------------------
# Sales by Category
# ----------------------------
sales_category = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(6,4))
sales_category.plot(kind="bar")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("../05_outputs/charts/sales_by_category.png")
plt.close()

# ----------------------------
# Sales by Region
# ----------------------------
sales_region = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(6,4))
sales_region.plot(kind="bar")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("../05_outputs/charts/sales_by_region.png")
plt.close()

# ----------------------------
# Orders by Month
# ----------------------------
orders_month = df["Order Month"].value_counts()

plt.figure(figsize=(8,4))
orders_month.plot(kind="bar")
plt.title("Orders by Month")
plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("../05_outputs/charts/orders_by_month.png")
plt.close()

# ----------------------------
# Sales Distribution
# ----------------------------
plt.figure(figsize=(6,4))
df["Sales"].plot(kind="hist", bins=20)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("../05_outputs/charts/sales_distribution.png")
plt.close()

print("\nEDA Completed Successfully!")
print("Charts saved in 05_outputs/charts/")