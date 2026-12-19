
import pandas as pd

df = pd.read_csv(
    "data/processed/usaid_cleaned.csv",
    low_memory=False
)

print("=" * 60)
print("BUSINESS RULE VALIDATION")
print("=" * 60)

# 1. Check zero and negative values
numeric_columns = [
    "weight_kilograms",
    "freight_cost_usd",
    "line_item_insurance_usd",
    "line_item_quantity",
    "line_item_value"
]

print("\n1. ZERO AND NEGATIVE VALUES")

for col in numeric_columns:
    print(f"\n{col}")
    print("Zero values:", (df[col] == 0).sum())
    print("Negative values:", (df[col] < 0).sum())

# 2. Delivery delay analysis
df["scheduled_delivery_date"] = pd.to_datetime(
    df["scheduled_delivery_date"], errors="coerce"
)

df["delivered_to_client_date"] = pd.to_datetime(
    df["delivered_to_client_date"], errors="coerce"
)

df["delivery_delay_days"] = (
    df["delivered_to_client_date"]
    - df["scheduled_delivery_date"]
).dt.days

print("\n2. DELIVERY DELAY ANALYSIS")

print("On-time deliveries:",
      (df["delivery_delay_days"] == 0).sum())

print("Early deliveries:",
      (df["delivery_delay_days"] < 0).sum())

print("Late deliveries:",
      (df["delivery_delay_days"] > 0).sum())

print("\nDelay statistics:")
print(df["delivery_delay_days"].describe())

# 3. Check extreme delivery delays
print("\n3. EXTREME DELIVERY DELAYS")

print(
    df.nlargest(
        10, "delivery_delay_days"
    )[
        [
            "country",
            "shipment_mode",
            "scheduled_delivery_date",
            "delivered_to_client_date",
            "delivery_delay_days"
        ]
    ].to_string(index=False)
)

# 4. Freight cost by shipment mode
print("\n4. FREIGHT COST BY SHIPMENT MODE")

print(
    df.groupby("shipment_mode")["freight_cost_usd"]
    .agg(["count", "mean", "median", "sum"])
    .round(2)
)

print("\nVALIDATION COMPLETED")
