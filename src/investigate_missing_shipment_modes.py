
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "usaid_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "reports" / "anomaly_investigation"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_FILE)

print("=" * 65)
print("MISSING SHIPMENT MODE INVESTIGATION")
print("=" * 65)

# 1. Record-level missing values

missing_records = df[df["shipment_mode"].isna()].copy()

print("\n1. RECORD-LEVEL ANALYSIS")

print("Total records:", len(df))
print("Missing shipment mode records:", len(missing_records))
print("Missing percentage:", round(
    len(missing_records) / len(df) * 100, 2
), "%")

# 2. ASN/DN-level analysis

asn_summary = (
    df.dropna(subset=["asn_dn"])
    .groupby("asn_dn")
    .agg(
        total_records=("id", "count"),
        missing_modes=("shipment_mode", lambda x: x.isna().sum()),
        known_modes=("shipment_mode", "nunique")
    )
    .reset_index()
)

asn_summary["mode_status"] = "Complete"

asn_summary.loc[
    (asn_summary["missing_modes"] > 0) &
    (asn_summary["missing_modes"] < asn_summary["total_records"]),
    "mode_status"
] = "Partially Missing"

asn_summary.loc[
    asn_summary["missing_modes"] == asn_summary["total_records"],
    "mode_status"
] = "Completely Missing"

print("\n2. ASN/DN-LEVEL ANALYSIS")

print(
    asn_summary["mode_status"].value_counts()
)

# 3. References with partial missing values

partial = asn_summary[
    asn_summary["mode_status"] == "Partially Missing"
]

complete_missing = asn_summary[
    asn_summary["mode_status"] == "Completely Missing"
]

print("\nPartially missing references:", len(partial))
print("Completely missing references:", len(complete_missing))

# 4. Save reports

missing_records.to_csv(
    OUTPUT_DIR / "missing_shipment_mode_records.csv",
    index=False
)

asn_summary.to_csv(
    OUTPUT_DIR / "shipment_mode_reference_summary.csv",
    index=False
)

partial.to_csv(
    OUTPUT_DIR / "partially_missing_mode_references.csv",
    index=False
)

complete_missing.to_csv(
    OUTPUT_DIR / "completely_missing_mode_references.csv",
    index=False
)

print("\n3. MOST COMMON KNOWN SHIPMENT MODES")

print(df["shipment_mode"].value_counts(dropna=False))

print("\nInvestigation completed.")
print("Original dataset was not modified.")

print(f"\nReports saved in: {OUTPUT_DIR}")
