import pandas as pd

# Load dataset
df = pd.read_csv("../01_data/raw/train.csv")

print("=" * 50)
print("DATASET INFORMATION")
print("=" * 50)

print("\nRows and Columns")
print(df.shape)

print("\nColumn Names")
print(df.columns)

print("\nData Types")
print(df.dtypes)

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicate Records")
print(df.duplicated().sum())

print("\nFirst Five Records")
print(df.head())

print("\nStatistical Summary")
print(df.describe())