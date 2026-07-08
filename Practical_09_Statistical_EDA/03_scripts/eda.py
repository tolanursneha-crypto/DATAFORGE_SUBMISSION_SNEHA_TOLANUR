# Placeholder EDA script\nprint('EDA script ready')\n
import pandas as pd
import os

# Create output folder
os.makedirs("../05_outputs/tables", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("../01_data/processed/dataforge_cleaned.csv")

# Display dataset information
print("Shape of Dataset:")
print(df.shape)

print("\nFirst 5 Rows:")
print(df.head())

# Numeric Summary
numeric_summary = df.describe().T
numeric_summary.to_csv("../05_outputs/tables/numeric_summary.csv")

# Missing Value Percentage
missing = (df.isna().mean() * 100).sort_values(ascending=False)
missing.to_csv("../05_outputs/tables/missing_percent.csv")

# Grouped Tables
category_sales = df.groupby("Category")["Sales"].sum()
category_sales.to_csv("../05_outputs/tables/category_sales.csv")

region_sales = df.groupby("Region")["Sales"].sum()
region_sales.to_csv("../05_outputs/tables/region_sales.csv")

state_sales = df.groupby("State")["Sales"].sum()
state_sales.to_csv("../05_outputs/tables/state_sales.csv")

shipmode_sales = df.groupby("Ship Mode")["Sales"].sum()
shipmode_sales.to_csv("../05_outputs/tables/shipmode_sales.csv")

# Top 10 Sales
top10 = df.nlargest(10, "Sales")
top10.to_csv("../05_outputs/tables/top10_sales.csv", index=False)

# Bottom 10 Sales
bottom10 = df.nsmallest(10, "Sales")
bottom10.to_csv("../05_outputs/tables/bottom10_sales.csv", index=False)

print("\nAll EDA tables generated successfully!")
print("Files saved in: 05_outputs/tables/")