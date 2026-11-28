import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------------------
# 1. Read the Customer Churn Dataset
# -----------------------------------------

df = pd.read_csv("customer_churn.csv")

print("First 5 Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nDataset Shape:")
print(df.shape)


# -----------------------------------------
# 2. Check for Missing Values
# -----------------------------------------

print("\nMissing Values:")
print(df.isnull().sum())


# -----------------------------------------
# 3. Handle Missing Values
# -----------------------------------------

# Convert TotalCharges to numeric
# Invalid/blank values become NaN
if "TotalCharges" in df.columns:
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"], errors="coerce"
    )

# Fill missing numerical values with median
numeric_columns = df.select_dtypes(include=np.number).columns

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())

# Fill missing categorical values with mode
categorical_columns = df.select_dtypes(include="object").columns

for column in categorical_columns:
    if df[column].isnull().sum() > 0:
        df[column] = df[column].fillna(df[column].mode()[0])


# -----------------------------------------
# 4. Remove Duplicate Records
# -----------------------------------------

print("\nNumber of duplicate records:",
      df.duplicated().sum())

df = df.drop_duplicates()


# -----------------------------------------
# 5. Summary Statistics
# -----------------------------------------

print("\nSummary Statistics:")
print(df.describe())
