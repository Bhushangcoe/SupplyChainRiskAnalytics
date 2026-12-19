
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "usaid_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "reports" / "anomaly_investigation"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_FILE)

date_columns = [
    "scheduled_delivery_date",
    "delivered_to_client_date"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")

# ------------------------------------------------------------
# 1. GROUP BY ASN/DN
# ------------------------------------------------------------

audit = (
    df.dropna(subset=["asn_dn"])
    .groupby("asn_dn")
    .agg(
        line_item_records=("id", "count"),

        country_unique=("country", "nunique"),
        country_missing=("country", "size"),

        mode_unique=("shipment_mode", "nunique"),
        scheduled_unique=("scheduled_delivery_date", "nunique"),
        delivered_unique=("delivered_to_client_date", "nunique"),

        country_nulls=("country", lambda x: x.isna().sum()),
        mode_nulls=("shipment_mode", lambda x: x.isna().sum()),
        scheduled_nulls=("scheduled_delivery_date", lambda x: x.isna().sum()),
        delivered_nulls=("delivered_to_client_date", lambda x: x.isna().sum())
    )
    .reset_index()
)

# ------------------------------------------------------------
# 2. IDENTIFY ACTUAL CONFLICTS
# ------------------------------------------------------------

audit["country_conflict"] = audit["country_unique"] > 1
audit["mode_conflict"] = audit["mode_unique"] > 1
audit["scheduled_date_conflict"] = audit["scheduled_unique"] > 1
audit["delivered_date_conflict"] = audit["delivered_unique"] > 1

conflict_columns = [
    "country_conflict",
    "mode_conflict",
    "scheduled_date_conflict",
    "delivered_date_conflict"
]

audit["has_conflict"] = audit[conflict_columns].any(axis=1)

# ------------------------------------------------------------
# 3. IDENTIFY MISSING VALUES
# ------------------------------------------------------------

missing_columns = [
    "country_nulls",
    "mode_nulls",
    "scheduled_nulls",
    "delivered_nulls"
]

audit["has_missing_values"] = (
    audit[missing_columns] > 0
).any(axis=1)

audit["quality_category"] = "Consistent"

audit.loc[
    audit["has_missing_values"],
    "quality_category"
] = "Missing values"

audit.loc[
    audit["has_conflict"],
    "quality_category"
] = "Conflicting values"

audit.loc[
    audit["has_conflict"] & audit["has_missing_values"],
    "quality_category"
] = "Conflict and missing values"

# ------------------------------------------------------------
# 4. SUMMARY
# ------------------------------------------------------------

print("=" * 65)
print("DETAILED ASN/DN QUALITY AUDIT")
print("=" * 65)

print(f"\nTotal references: {len(audit)}")

print("\nQuality categories:")

print(
    audit["quality_category"]
    .value_counts()
    .to_string()
)

print("\nActual conflicting references:")

for col in conflict_columns:
    print(f"{col}: {audit[col].sum()}")

print("\nReferences with missing values:")

for col in missing_columns:
    print(f"{col}: {(audit[col] > 0).sum()}")

# ------------------------------------------------------------
# 5. INVESTIGATE MULTIPLE SCHEDULED DATES
# ------------------------------------------------------------

scheduled_conflicts = audit[
    audit["scheduled_date_conflict"]
]["asn_dn"]

scheduled_details = df[
    df["asn_dn"].isin(scheduled_conflicts)
][[
    "asn_dn",
    "id",
    "country",
    "shipment_mode",
    "scheduled_delivery_date",
    "delivered_to_client_date"
]].sort_values(["asn_dn", "scheduled_delivery_date"])

print("\nReferences with multiple scheduled dates:")

print(
    scheduled_details.to_string(index=False)
)

# ------------------------------------------------------------
# 6. SAVE REPORTS
# ------------------------------------------------------------

audit.to_csv(
    OUTPUT_DIR / "asn_dn_detailed_quality_audit.csv",
    index=False
)

audit[audit["has_conflict"]].to_csv(
    OUTPUT_DIR / "asn_dn_actual_conflicts.csv",
    index=False
)

audit[audit["has_missing_values"]].to_csv(
    OUTPUT_DIR / "asn_dn_missing_values.csv",
    index=False
)

scheduled_details.to_csv(
    OUTPUT_DIR / "asn_dn_scheduled_date_conflicts.csv",
    index=False
)

print("\nDetailed audit completed successfully.")
print(f"Reports saved in: {OUTPUT_DIR}")
