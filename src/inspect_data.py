
import pandas as pd
from pathlib import Path

# Dataset location
file_path = Path("data/raw/usaid_shipment_pricing.csv")

# Check whether file exists
if not file_path.exists():
    raise FileNotFoundError(f"Dataset not found: {file_path}")

print("=" * 60)
print("GLOBAL SUPPLY CHAIN - DATASET INSPECTION")
print("=" * 60)

# Load dataset
df = pd.read_csv(file_path, low_memory=False)

# 1. Dataset dimensions
print("\n1. DATASET DIMENSIONS")
print("Total rows:", df.shape[0])
print("Total columns:", df.shape[1])

# 2. Column names
print("\n2. COLUMN NAMES")
print(df.columns.tolist())

# 3. First five records
print("\n3. FIRST FIVE RECORDS")
print(df.head().to_string())

# 4. Data types
print("\n4. DATA TYPES")
print(df.dtypes)

# 5. Missing values
print("\n5. MISSING VALUES")
missing = df.isnull().sum()
print(missing[missing > 0].sort_values(ascending=False))

# 6. Duplicate records
print("\n6. DUPLICATE RECORDS")
print("Duplicates:", df.duplicated().sum())

# 7. Dataset memory usage
print("\n7. MEMORY USAGE")
print(f"{df.memory_usage(deep=True).sum() / (1024**2):.2f} MB")

print("\n" + "=" * 60)
print("INSPECTION COMPLETED")
print("=" * 60)
