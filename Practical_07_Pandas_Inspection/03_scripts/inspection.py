# Placeholder inspection script\nprint('Inspection script ready')\n
import pandas as pd
import os

# Load Dataset
df = pd.read_csv("../01_data/raw/train.csv")

# Display Information
print("Shape:")
print(df.shape)

print("\nFirst 5 Rows:")
print(df.head())

print("\nLast 5 Rows:")
print(df.tail())

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

# Create Schema Audit Table
schema = pd.DataFrame({
    "Column Name": df.columns,
    "Data Type": [str(df[col].dtype) for col in df.columns],
    "Missing Values": [df[col].isna().sum() for col in df.columns],
    "Unique Values": [df[col].nunique() for col in df.columns],
    "Sample Value": [
        df[col].dropna().iloc[0] if not df[col].dropna().empty else ""
        for col in df.columns
    ]
})

# Create output folder
os.makedirs("../05_outputs/tables", exist_ok=True)

# Export CSV
schema.to_csv("../05_outputs/tables/schema_audit.csv", index=False)

print("\nSchema Audit Created Successfully!")