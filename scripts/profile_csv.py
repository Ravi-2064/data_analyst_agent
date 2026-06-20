"""Quick CSV profiler for the data analyst agent."""
import sys
from pathlib import Path

import pandas as pd


def profile_csv(path: str) -> None:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"File not found: {path}")

    df = pd.read_csv(p)
    print(f"File: {p.name}")
    print(f"Rows: {len(df):,}  |  Columns: {len(df.columns)}")
    print("\n--- Columns ---")
    for col in df.columns:
        null_pct = df[col].isna().mean() * 100
        dtype = df[col].dtype
        print(f"  {col}: {dtype} ({null_pct:.1f}% null)")

    print("\n--- Sample (5 rows) ---")
    print(df.head().to_string())

    print("\n--- Numeric summary ---")
    num = df.select_dtypes(include="number")
    if not num.empty:
        print(num.describe().to_string())
    else:
        print("  (no numeric columns)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/profile_csv.py <path-to-csv>")
        sys.exit(1)
    profile_csv(sys.argv[1])
