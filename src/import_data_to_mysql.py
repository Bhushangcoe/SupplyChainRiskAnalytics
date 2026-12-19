
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, URL, Float, BigInteger
from getpass import getpass

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "usaid_cleaned.csv"

print("=" * 55)
print("SUPPLY CHAIN DATA - MYSQL IMPORT")
print("=" * 55)

# Read cleaned CSV
df = pd.read_csv(INPUT_FILE)

print("\nCSV loaded successfully.")
print("Total records:", len(df))
print("Total columns:", len(df.columns))

# MySQL connection details
password = getpass("Enter your MySQL root password: ")

connection_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password=password,
    host="localhost",
    port=3306,
    database="supply_chain_analytics"
)

engine = create_engine(connection_url)

# Define suitable column types
column_types = {
    "id": BigInteger(),
    "line_item_quantity": BigInteger(),
    "line_item_value": Float(),
    "pack_price": Float(),
    "unit_price": Float(),
    "weight_kilograms": Float(),
    "freight_cost_usd": Float(),
    "line_item_insurance_usd": Float()
}

try:
    with engine.connect() as connection:
        print("\nMySQL connection successful.")

    print("\nImporting data into MySQL...")

    df.to_sql(
        name="shipments",
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=1000,
        dtype=column_types
    )

    print("\nImport completed successfully!")

    with engine.connect() as connection:
        result = connection.exec_driver_sql(
            "SELECT COUNT(*) FROM shipments"
        )
        count = result.scalar()

    print("Records imported:", count)

    if count == len(df):
        print("\nSUCCESS: All records imported correctly.")
    else:
        print("\nWARNING: Record counts do not match.")

except Exception as error:
    print("\nIMPORT FAILED")
    print("Error:", error)

finally:
    engine.dispose()
