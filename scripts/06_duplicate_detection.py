from pathlib import Path
import pandas as pd

DATASET_DIR = Path("dataset")


def check_exact_duplicates(dataset_dir: Path) -> None:
    """Count exact full-row duplicates across all 9 CSV files."""
    print("=== 1. EXACT FULL-ROW DUPLICATES ===")
    for csv_path in sorted(dataset_dir.glob("*.csv")):
        df = pd.read_csv(csv_path)
        dup_cnt = int(df.duplicated().sum())
        print(f"  {csv_path.name}: {dup_cnt:,} exact duplicate rows (out of {len(df):,})")
    print()


def check_geo_and_city_consistency(dataset_dir: Path) -> None:
    """Inspect geolocation multiplicity and city/state casing/accent variations."""
    geo = pd.read_csv(dataset_dir / "olist_geolocation_dataset.csv")
    cust = pd.read_csv(dataset_dir / "olist_customers_dataset.csv")
    sell = pd.read_csv(dataset_dir / "olist_sellers_dataset.csv")

    print("=== 2. GEOLOCATION MULTIPLICITY ===")
    print(f"  Total rows: {len(geo):,}")
    print(f"  Unique zip prefixes: {geo['geolocation_zip_code_prefix'].nunique():,}")
    print(
        "  Max rows for a single zip prefix: "
        f"{geo['geolocation_zip_code_prefix'].value_counts().max():,}\n"
    )

    print("=== 3. CITY/STATE CASING & ACCENT CHECK ===")
    for name, df, city_col, state_col in [
        ("customers", cust, "customer_city", "customer_state"),
        ("sellers", sell, "seller_city", "seller_state"),
        ("geolocation", geo, "geolocation_city", "geolocation_state"),
    ]:
        non_lower = int((df[city_col] != df[city_col].str.lower().str.strip()).sum())
        non_ascii = int(df[city_col].str.contains(r"[^\x00-\x7F]", regex=True, na=False).sum())
        bad_state = int((df[state_col].str.len() != 2).sum())
        print(
            f"  {name}: non_lower_or_spaces={non_lower:,} | "
            f"non_ascii_cities={non_ascii:,} | invalid_state_len={bad_state:,}"
        )


if __name__ == "__main__":
    check_exact_duplicates(DATASET_DIR)
    check_geo_and_city_consistency(DATASET_DIR)
