from pathlib import Path
import pandas as pd

DATASET_DIR = Path("dataset")


def inspect_dtypes(dataset_dir: Path) -> None:
    """Print column data types and null counts for all CSV files."""
    csv_files = sorted(dataset_dir.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in {dataset_dir.resolve()}")

    for csv_path in csv_files:
        df = pd.read_csv(csv_path)
        summary = pd.DataFrame({
            "dtype": df.dtypes.astype(str),
            "non_null": df.notna().sum(),
            "null_count": df.isna().sum(),
            "null_pct": (df.isna().mean() * 100).round(2),
        })
        print(f"=== {csv_path.name} ({len(df):,} rows) ===")
        print(summary.to_string())
        print()


if __name__ == "__main__":
    inspect_dtypes(DATASET_DIR)
