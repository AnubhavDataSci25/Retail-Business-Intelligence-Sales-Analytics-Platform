from pathlib import Path
import pandas as pd

DATASET_DIR = Path("dataset")


def inspect_csv_dimensions(dataset_dir: Path) -> None:
    """Print row counts, column counts, and column names for all CSV files."""
    csv_files = sorted(dataset_dir.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in {dataset_dir.resolve()}")

    print(f"Found {len(csv_files)} CSV files in '{dataset_dir}':\n")
    for csv_path in csv_files:
        df = pd.read_csv(csv_path)
        print(f"=== {csv_path.name} ===")
        print(f"Rows: {df.shape[0]:,} | Columns: {df.shape[1]}")
        print(f"Columns: {list(df.columns)}\n")


if __name__ == "__main__":
    inspect_csv_dimensions(DATASET_DIR)
