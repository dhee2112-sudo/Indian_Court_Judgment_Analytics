
import pandas as pd

file_path = "data/raw/metadata_sample.parquet"

# Load the Parquet file
df = pd.read_parquet(file_path)

# Basic dataset information
print("\n--- DATASET OVERVIEW ---")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# Data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# Display sample records
print("\n--- FIRST 5 RECORDS ---")
print(df.head().to_string())

# Missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# Dataset summary
print("\n--- DATASET INFORMATION ---")
df.info()
