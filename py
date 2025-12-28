import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the dataset (using Seaborn's built-in Iris dataset for convenience)
df = sns.load_dataset('iris')

# Display the first 5 rows
print("--- First 5 Rows ---")
print(df.head())

# Check structure and missing values
print("\n--- Data Info ---")
print(df.info())

# Checking for null values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# Cleaning: Even though Iris is usually clean, we use dropna() as a best practice
df_cleaned = df.dropna()
