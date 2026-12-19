
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "processed" / "usaid_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "reports" / "anomaly_investigation"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_FILE)

# Keep records where both costs are available
analysis = df[
    df["freight_cost_usd"].notna() &
    df["line_item_value"].notna() &
    (df["line_item_value"] > 0)
].copy()

# Calculate freight cost as a percentage of product value
analysis["freight_cost_percentage"] = (
    analysis["freight_cost_usd"] /
    analysis["line_item_value"]
) * 100

print("=" * 65)
print("FREIGHT COST TO PRODUCT VALUE INVESTIGATION")
print("=" * 65)

print("\n1. ANALYSIS COVERAGE")
print("Total dataset records:", len(df))
print("Records available for analysis:", len(analysis))
print("Excluded records:", len(df) - len(analysis))

print("\n2. FREIGHT COST PERCENTAGE STATISTICS")
print(analysis["freight_cost_percentage"].describe().round(2))

print("\n3. HIGHEST FREIGHT COST PERCENTAGES")

columns = [
    "id",
    "country",
    "shipment_mode",
    "vendor",
    "line_item_value",
    "freight_cost_usd",
    "freight_cost_percentage"
]

print(
    analysis.nlargest(15, "freight_cost_percentage")[columns]
    .round(2)
    .to_string(index=False)
)

print("\n4. AVERAGE FREIGHT COST PERCENTAGE BY MODE")

print(
    analysis.groupby("shipment_mode", dropna=False)
    ["freight_cost_percentage"]
    .agg(["count", "mean", "median"])
    .round(2)
)

# Save the detailed analysis
analysis.to_csv(
    OUTPUT_DIR / "freight_cost_percentage_analysis.csv",
    index=False
)

print("\nInvestigation completed.")
print("Original dataset was not modified.")
print("Report saved:", OUTPUT_DIR)
