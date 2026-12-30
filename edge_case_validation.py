from pathlib import Path
import pandas as pd

folder = Path("data") / "transformed"

files = [
    "customers_transformed.csv",
    "products_transformed.csv",
    "sales_transformed.csv",
    "transactions_transformed.csv",
    "monthly_sales_summary.csv",
    "customer_sales_summary.csv",
]

print("\n========== EDGE-CASE VALIDATION ==========")

for filename in files:
    path = folder / filename
    print(f"\n--- {filename} ---")

    if not path.exists():
        print("RESULT: FAIL - File is missing")
        continue

    try:
        df = pd.read_csv(path)

        print(f"Rows: {len(df)}")
        print(f"Empty dataset: {df.empty}")
        print(f"Duplicate complete rows: {df.duplicated().sum()}")
        print(f"Total missing values: {df.isna().sum().sum()}")

        for column in df.columns:
            name = column.lower()

            if any(word in name for word in ["quantity", "price", "amount", "total"]):
                values = pd.to_numeric(df[column], errors="coerce")
                print(
                    f"{column}: invalid numeric values={values.isna().sum()}, "
                    f"negative values={(values < 0).sum()}"
                )

            if "date" in name:
                dates = pd.to_datetime(df[column], errors="coerce")
                print(f"{column}: invalid dates={dates.isna().sum()}")

    except Exception as exc:
        print(f"RESULT: ERROR - {type(exc).__name__}: {exc}")

print("\n========== EXISTING QUALITY SUMMARY ==========")

summary = Path("data") / "quality_reports" / "data_quality_summary.txt"

if summary.exists():
    print(summary.read_text(encoding="utf-8"))
else:
    print("Quality summary file not found.")
