
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "usaid_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "reports" / "anomaly_investigation"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_FILE)

# Convert delivery dates
date_columns = [
    "scheduled_delivery_date",
    "delivered_to_client_date"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")

df["delivery_delay_days"] = (
    df["delivered_to_client_date"] -
    df["scheduled_delivery_date"]
).dt.days

# Remove records without ASN/DN
df = df[df["asn_dn"].notna()].copy()

# Group records by ASN/DN
audit = (
    df.groupby("asn_dn")
    .agg(
        line_item_records=("id", "count"),
        country_count=("country", "nunique"),
        shipment_mode_count=("shipment_mode", "nunique"),
        scheduled_date_count=("scheduled_delivery_date", "nunique"),
        delivered_date_count=("delivered_to_client_date", "nunique"),
        delay_count=("delivery_delay_days", "nunique"),
        average_delay=("delivery_delay_days", "mean"),
        maximum_delay=("delivery_delay_days", "max"),
        minimum_delay=("delivery_delay_days", "min")
    )
    .reset_index()
)

# Identify inconsistent references
audit["reference_consistent"] = (
    (audit["country_count"] == 1) &
    (audit["shipment_mode_count"] == 1) &
    (audit["scheduled_date_count"] == 1) &
    (audit["delivered_date_count"] == 1)
)

# Summary
print("=" * 65)
print("ASN/DN REFERENCE INTEGRITY AUDIT")
print("=" * 65)

print(f"\nTotal ASN/DN references: {len(audit)}")

print(
    "\nReferences with multiple line items:",
    (audit["line_item_records"] > 1).sum()
)

print(
    "References with inconsistent countries:",
    (audit["country_count"] > 1).sum()
)

print(
    "References with inconsistent shipment modes:",
    (audit["shipment_mode_count"] > 1).sum()
)

print(
    "References with multiple scheduled dates:",
    (audit["scheduled_date_count"] > 1).sum()
)

print(
    "References with multiple delivery dates:",
    (audit["delivered_date_count"] > 1).sum()
)

print(
    "References with multiple delay values:",
    (audit["delay_count"] > 1).sum()
)

print(
    "\nConsistent references:",
    audit["reference_consistent"].sum()
)

print(
    "Inconsistent references:",
    (~audit["reference_consistent"]).sum()
)

# Save complete audit
audit.to_csv(
    OUTPUT_DIR / "asn_dn_integrity_audit.csv",
    index=False
)

# Save inconsistent references separately
audit[
    ~audit["reference_consistent"]
].to_csv(
    OUTPUT_DIR / "inconsistent_asn_dn_references.csv",
    index=False
)

print("\nTop 10 references with most line items:")

print(
    audit.sort_values(
        "line_item_records",
        ascending=False
    ).head(10).to_string(index=False)
)

print("\nAudit completed successfully.")
print(f"Reports saved in: {OUTPUT_DIR}")
