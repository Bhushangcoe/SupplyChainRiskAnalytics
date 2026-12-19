
import pandas as pd

df = pd.read_csv(
    "data/processed/usaid_cleaned.csv",
    low_memory=False
)

print("=" * 60)
print("DATA QUALITY REPORT")
print("=" * 60)

# 1. Missing values by column
print("\n1. MISSING VALUES BY COLUMN")

missing = df.isnull().sum()

report = pd.DataFrame({
    "Missing_Count": missing,
    "Missing_Percentage": (missing / len(df) * 100).round(2)
})

report = report[report["Missing_Count"] > 0]
print(report.sort_values("Missing_Count", ascending=False))

# 2. Date quality
date_columns = [
    "pq_first_sent_to_client_date",
    "po_sent_to_vendor_date",
    "scheduled_delivery_date",
    "delivered_to_client_date",
    "delivery_recorded_date"
]

print("\n2. DATE COLUMN ANALYSIS")

for col in date_columns:
    print(f"\n{col}")
    print("Valid dates:", df[col].notna().sum())
    print("Missing dates:", df[col].isna().sum())

# 3. Numeric column quality
numeric_columns = [
    "weight_kilograms",
    "freight_cost_usd",
    "line_item_insurance_usd",
    "line_item_quantity",
    "line_item_value"
]

print("\n3. NUMERIC COLUMN ANALYSIS")

for col in numeric_columns:
    print(f"\n{col}")
    print(df[col].describe())

# 4. Shipment mode distribution
print("\n4. SHIPMENT MODE DISTRIBUTION")
print(df["shipment_mode"].value_counts(dropna=False))

# 5. Country distribution
print("\n5. TOP 10 COUNTRIES")
print(df["country"].value_counts().head(10))

print("\nREPORT COMPLETED")
