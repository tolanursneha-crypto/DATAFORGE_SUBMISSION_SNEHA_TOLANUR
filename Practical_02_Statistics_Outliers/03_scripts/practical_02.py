import pandas as pd

# Load Dataset
df = pd.read_csv("../01_data/raw/train.csv")

print("="*60)
print("PRACTICAL 2 : STATISTICS & OUTLIER DETECTION")
print("="*60)

print("\nDataset Shape")
print(df.shape)

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicate Records")
print(df.duplicated().sum())

sales = df["Sales"]

print("\nDescriptive Statistics")
print("Count :", sales.count())
print("Sum :", sales.sum())
print("Mean :", sales.mean())
print("Median :", sales.median())
print("Mode :", sales.mode()[0])
print("Minimum :", sales.min())
print("Maximum :", sales.max())
print("Range :", sales.max()-sales.min())
print("Standard Deviation :", sales.std())
print("Variance :", sales.var())

Q1 = sales.quantile(0.25)
Q2 = sales.quantile(0.50)
Q3 = sales.quantile(0.75)

print("\nQuartiles")
print("Q1 :", Q1)
print("Q2 :", Q2)
print("Q3 :", Q3)

IQR = Q3-Q1

print("\nIQR :", IQR)

Lower = Q1-(1.5*IQR)
Upper = Q3+(1.5*IQR)

print("\nLower Limit :", Lower)
print("Upper Limit :", Upper)

outliers = df[(df["Sales"]<Lower) | (df["Sales"]>Upper)]

print("\nNumber of Outliers :", len(outliers))

clean_df = df[(df["Sales"]>=Lower) & (df["Sales"]<=Upper)]

clean_df.to_csv("../01_data/processed/train_cleaned.csv",index=False)

print("\nCleaned dataset saved successfully.")