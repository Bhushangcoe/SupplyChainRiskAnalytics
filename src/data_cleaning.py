
import pandas as pd
from pathlib import Path

# File paths
input_file = Path("data/raw/usaid_shipment_pricing.csv")
output_file = Path("data/processed/usaid_cleaned.csv")

# Load original dataset
df = pd.read_csv(input_file, low_memory=False)

print("Starting data cleaning...")
print("Original shape:", df.shape)

# 1. Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(r"[^a-z0-9]+", "_", regex=True)
    .str.strip("_")
)

# 2. Remove exact duplicate records
df = df.drop_duplicates()

# 3. Clean text columns
text_columns = df.select_dtypes(include=["object", "str"]).columns

for col in text_columns:
    df[col] = df[col].str.strip()
    df[col] = df[col].replace("", pd.NA)

# 4. Convert numeric columns
numeric_columns = [
    "weight_kilograms",
    "freight_cost_usd",
    "line_item_insurance_usd",
    "line_item_quantity",
    "line_item_value",
    "pack_price",
    "unit_price"
]

for col in numeric_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(
            df[col].astype("string").str.replace(",", "", regex=False),
            errors="coerce"
        )

# 5. Convert date columns
date_columns = [
    "pq_first_sent_to_client_date",
    "po_sent_to_vendor_date",
    "scheduled_delivery_date",
    "delivered_to_client_date",
    "delivery_recorded_date"
]

for col in date_columns:
    if col in df.columns:
        df[col] = pd.to_datetime(
            df[col],
            errors="coerce"
        )

# 6. Save cleaned dataset
output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

# 7. Cleaning report
print("\nCLEANING COMPLETED")
print("Final shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate records:", df.duplicated().sum())
print("Saved to:", output_file)
print("\nData types:")
print(df.dtypes)

