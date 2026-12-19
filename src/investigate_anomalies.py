
import pandas as pd
from pathlib import Path

# ============================================================
# SUPPLY CHAIN RISK ANALYTICS
# ADVANCED ANOMALY INVESTIGATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "usaid_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "reports" / "anomaly_investigation"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_FILE)

print("=" * 65)
print("SUPPLY CHAIN ANOMALY INVESTIGATION")
print("=" * 65)

print(f"\nTotal records: {len(df):,}")
print(f"Total columns: {len(df.columns)}")


# ============================================================
# 1. ZERO VALUE INVESTIGATION
# ============================================================

print("\n1. ZERO VALUE INVESTIGATION")

zero_columns = [
    "weight_kilograms",
    "line_item_insurance_usd",
    "line_item_value"
]

for column in zero_columns:

    values = pd.to_numeric(df[column], errors="coerce")
    zero_records = df.loc[values == 0].copy()

    print(f"\n{column}")
    print(f"Zero records: {len(zero_records)}")

    if not zero_records.empty:
        zero_records.to_csv(
            OUTPUT_DIR / f"zero_{column}.csv",
            index=False
        )


# ============================================================
# 2. DELIVERY DELAY CALCULATION
# ============================================================

print("\n2. DELIVERY DELAY ANALYSIS")

date_columns = [
    "scheduled_delivery_date",
    "delivered_to_client_date"
]

for column in date_columns:
    df[column] = pd.to_datetime(
        df[column],
        errors="coerce",
        format="mixed"
    )

invalid_dates = df[
    df[date_columns].isna().any(axis=1)
]

print(f"Records with missing/invalid delivery dates: {len(invalid_dates)}")

invalid_dates.to_csv(
    OUTPUT_DIR / "invalid_delivery_dates.csv",
    index=False
)

# Calculate delivery delay in days

df["delivery_delay_days"] = (
    df["delivered_to_client_date"] -
    df["scheduled_delivery_date"]
).dt.days

valid_df = df.dropna(
    subset=["delivery_delay_days"]
).copy()

valid_df["delivery_delay_days"] = (
    valid_df["delivery_delay_days"].astype(int)
)

# Delivery classification

valid_df["delivery_status"] = "On Time"

valid_df.loc[
    valid_df["delivery_delay_days"] < 0,
    "delivery_status"
] = "Early"

valid_df.loc[
    valid_df["delivery_delay_days"] > 0,
    "delivery_status"
] = "Late"

print("\nDelivery performance:")

print(
    valid_df["delivery_status"]
    .value_counts()
    .reindex(["On Time", "Early", "Late"], fill_value=0)
)

print("\nDelivery delay statistics:")

print(
    valid_df["delivery_delay_days"].describe().round(2)
)

valid_df.to_csv(
    OUTPUT_DIR / "delivery_delay_analysis.csv",
    index=False
)


# ============================================================
# 3. EXTREME DELIVERY DELAYS
# ============================================================

print("\n3. EXTREME DELIVERY DELAYS")

for threshold in [30, 60, 90]:

    extreme = valid_df[
        valid_df["delivery_delay_days"] > threshold
    ].copy()

    print(
        f"\nRecords delayed more than {threshold} days: "
        f"{len(extreme)}"
    )

    extreme.to_csv(
        OUTPUT_DIR / f"delay_over_{threshold}_days.csv",
        index=False
    )

top_delays = valid_df.nlargest(
    20,
    "delivery_delay_days"
)

display_columns = [
    "asn_dn",
    "country",
    "shipment_mode",
    "scheduled_delivery_date",
    "delivered_to_client_date",
    "delivery_delay_days"
]

print("\nTop 20 delayed records:")

print(
    top_delays[display_columns].to_string(index=False)
)

top_delays.to_csv(
    OUTPUT_DIR / "top_20_delivery_delays.csv",
    index=False
)


# ============================================================
# 4. ASN/DN SHIPMENT REFERENCE INVESTIGATION
# ============================================================

print("\n4. ASN/DN REFERENCE INVESTIGATION")

valid_asn = valid_df[
    valid_df["asn_dn"].notna()
].copy()

print(
    f"Records with ASN/DN: {len(valid_asn)}"
)

print(
    f"Unique ASN/DN references: "
    f"{valid_asn['asn_dn'].nunique()}"
)

print(
    f"Records belonging to repeated ASN/DN references: "
    f"{valid_asn['asn_dn'].duplicated(keep=False).sum()}"
)

# Aggregate line items by ASN/DN and country.
# These are reference groups, not guaranteed unique shipments.

asn_analysis = (
    valid_asn
    .groupby(["asn_dn", "country"], dropna=False)
    .agg(
        line_item_records=("id", "count"),
        scheduled_dates=("scheduled_delivery_date", "nunique"),
        delivered_dates=("delivered_to_client_date", "nunique"),
        average_delay=("delivery_delay_days", "mean"),
        maximum_delay=("delivery_delay_days", "max")
    )
    .reset_index()
)

print("\nTop 15 ASN/DN reference groups by maximum delay:")

print(
    asn_analysis
    .sort_values("maximum_delay", ascending=False)
    .head(15)
    .to_string(index=False)
)

asn_analysis.to_csv(
    OUTPUT_DIR / "asn_dn_reference_analysis.csv",
    index=False
)


# ============================================================
# 5. COUNTRY-WISE DELIVERY RISK
# ============================================================

print("\n5. COUNTRY-WISE DELIVERY RISK")

country_analysis = (
    valid_df
    .groupby("country")
    .agg(
        total_records=("delivery_delay_days", "count"),
        average_delay=("delivery_delay_days", "mean"),
        maximum_delay=("delivery_delay_days", "max"),
        late_records=(
            "delivery_delay_days",
            lambda x: (x > 0).sum()
        ),
        early_records=(
            "delivery_delay_days",
            lambda x: (x < 0).sum()
        ),
        on_time_records=(
            "delivery_delay_days",
            lambda x: (x == 0).sum()
        )
    )
)

country_analysis["late_percentage"] = (
    country_analysis["late_records"] /
    country_analysis["total_records"] * 100
)

country_analysis = country_analysis.sort_values(
    "late_percentage",
    ascending=False
)

print("\nTop 10 countries by late delivery percentage:")

print(country_analysis.head(10).round(2))

country_analysis.to_csv(
    OUTPUT_DIR / "country_delay_analysis.csv"
)


# ============================================================
# 6. SHIPMENT MODE DELIVERY PERFORMANCE
# ============================================================

print("\n6. SHIPMENT MODE DELIVERY PERFORMANCE")

mode_analysis = (
    valid_df
    .groupby("shipment_mode")
    .agg(
        total_records=("delivery_delay_days", "count"),
        average_delay=("delivery_delay_days", "mean"),
        late_records=(
            "delivery_delay_days",
            lambda x: (x > 0).sum()
        ),
        on_time_records=(
            "delivery_delay_days",
            lambda x: (x == 0).sum()
        )
    )
)

mode_analysis["late_percentage"] = (
    mode_analysis["late_records"] /
    mode_analysis["total_records"] * 100
)

print("\nShipment mode performance:")

print(mode_analysis.round(2))

mode_analysis.to_csv(
    OUTPUT_DIR / "shipment_mode_delivery_analysis.csv"
)


# ============================================================
# 7. FINAL SUMMARY
# ============================================================

print("\n" + "=" * 65)
print("ANOMALY INVESTIGATION COMPLETED")
print("=" * 65)

print(f"\nValid delivery records: {len(valid_df):,}")

print(
    f"Invalid/missing date records: {len(invalid_dates):,}"
)

print(
    f"Late delivery records: "
    f"{(valid_df['delivery_delay_days'] > 0).sum():,}"
)

print(
    f"Extreme delays above 90 days: "
    f"{(valid_df['delivery_delay_days'] > 90).sum():,}"
)

print(f"\nReports saved in:\n{OUTPUT_DIR}")

print("\nOriginal dataset was not modified.")
