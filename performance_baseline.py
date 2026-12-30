from pathlib import Path
from time import perf_counter
import pandas as pd
import statistics

folder = Path("data") / "transformed"

files = [
    "customers_transformed.csv",
    "products_transformed.csv",
    "sales_transformed.csv",
    "transactions_transformed.csv",
    "monthly_sales_summary.csv",
    "customer_sales_summary.csv",
]

print("\n========== CSV PERFORMANCE BASELINE ==========")

total_rows = 0
total_bytes = 0
total_times = []

for filename in files:
    path = folder / filename

    if not path.exists():
        print(f"SKIPPED: {filename} - file not found")
        continue

    timings = []
    rows = 0

    for _ in range(3):
        start = perf_counter()
        df = pd.read_csv(path)
        elapsed = perf_counter() - start
        timings.append(elapsed)
        rows = len(df)

    average_time = statistics.mean(timings)
    file_size = path.stat().st_size

    total_rows += rows
    total_bytes += file_size
    total_times.append(average_time)

    print(f"\nFile: {filename}")
    print(f"Rows: {rows}")
    print(f"Size: {file_size / 1024:.2f} KB")
    print(f"Average read time: {average_time:.6f} seconds")

print("\n========== OVERALL BASELINE ==========")
print(f"Total rows read per iteration: {total_rows}")
print(f"Total file size: {total_bytes / 1024:.2f} KB")
print(f"Sum of average file read times: {sum(total_times):.6f} seconds")
print("Note: timings are local CSV read measurements, not full pipeline runtime.")
