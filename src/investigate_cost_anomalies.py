
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "processed" / "usaid_cleaned.csv"

df = pd.read_csv(INPUT_FILE)

cost_columns = [
    "line_item_value",
    "freight_cost_usd",
    "line_item_insurance_usd"
]

print("=" * 60)
print("SHIPMENT COST INVESTIGATION")
print("=" * 60)

for column in cost_columns:
    print(f"\n{'=' * 45}")
    print(f"ANALYSIS: {column}")
    print("=" * 45)

    print("\nBasic statistics:")
    print(df[column].describe())

    print("\nZero values:", (df[column] == 0).sum())
    print("Missing values:", df[column].isna().sum())
    print("Negative values:", (df[column] < 0).sum())

    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)
    iqr = q3 - q1

    upper_limit = q3 + (1.5 * iqr)
    lower_limit = q1 - (1.5 * iqr)

    unusual = df[
        (df[column] > upper_limit) |
        (df[column] < lower_limit)
    ]

    print("\nPotential statistical outliers:", len(unusual))
    print("Lower limit:", round(lower_limit, 2))
    print("Upper limit:", round(upper_limit, 2))

print("\nInvestigation completed.")
print("Original dataset was not modified.")
