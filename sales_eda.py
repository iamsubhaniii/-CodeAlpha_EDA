import pandas as pd

# Load dataset
df = pd.read_csv("salesRec.csv")

print("First 5 rows:")
print(df.head())

print("\nInfo:")
print(df.info())

print("\nStats:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())