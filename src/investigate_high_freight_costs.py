
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "processed" / "usaid_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "reports" / "anomaly_investigation"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_FILE)

# Calculate IQR limits
q1 = df["freight_cost_usd"].quantile(0.25)
q3 = df["freight_cost_usd"].quantile(0.75)
iqr = q3 - q1
upper_limit = q3 + (1.5 * iqr)

# Identify high freight-cost records
high_cost = df[df["freight_cost_usd"] > upper_limit].copy()

print("=" * 60)
print("HIGH FREIGHT COST INVESTIGATION")
print("=" * 60)

print("\nTotal high-cost records:", len(high_cost))
print("Upper IQR limit:", round(upper_limit, 2))

print("\n1. TOP COUNTRIES")
print(
    high_cost.groupby("country")
    .agg(
        records=("id", "count"),
        average_freight=("freight_cost_usd", "mean"),
        total_freight=("freight_cost_usd", "sum")
    )
    .sort_values("total_freight", ascending=False)
    .head(10)
    .round(2)
)

print("\n2. SHIPMENT MODE ANALYSIS")
print(
    high_cost.groupby("shipment_mode", dropna=False)
    .agg(
        records=("id", "count"),
        average_freight=("freight_cost_usd", "mean"),
        total_freight=("freight_cost_usd", "sum")
    )
    .sort_values("total_freight", ascending=False)
    .round(2)
)

print("\n3. TOP VENDORS")
print(
    high_cost.groupby("vendor")
    .agg(
        records=("id", "count"),
        average_freight=("freight_cost_usd", "mean"),
        total_freight=("freight_cost_usd", "sum")
    )
    .sort_values("total_freight", ascending=False)
    .head(10)
    .round(2)
)

print("\n4. TOP 15 HIGHEST FREIGHT COST RECORDS")
columns = [
    "id",
    "country",
    "shipment_mode",
    "vendor",
    "freight_cost_usd",
    "line_item_value",
    "line_item_insurance_usd"
]

print(
    high_cost.nlargest(15, "freight_cost_usd")[columns]
    .to_string(index=False)
)

# Save report without modifying original data
high_cost.to_csv(
    OUTPUT_DIR / "high_freight_cost_records.csv",
    index=False
)

print("\nInvestigation completed.")
print("Original dataset was not modified.")
print("Report saved:", OUTPUT_DIR)
