from pathlib import Path
import pandas as pd

DATASET_DIR = Path("dataset")

TIMESTAMP_COLS = {
    "olist_orders_dataset.csv": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ],
    "olist_order_items_dataset.csv": ["shipping_limit_date"],
    "olist_order_reviews_dataset.csv": ["review_creation_date", "review_answer_timestamp"],
}


def validate_timestamps(dataset_dir: Path) -> None:
    """Verify all non-null timestamp strings parse cleanly to datetime."""
    print("=== 1. TIMESTAMP PARSE VALIDATION ===")
    for filename, cols in TIMESTAMP_COLS.items():
        df = pd.read_csv(dataset_dir / filename)
        for col in cols:
            non_null = df[col].dropna()
            parsed = pd.to_datetime(non_null, errors="coerce")
            failed = int(parsed.isna().sum())
            print(f"  {filename} -> {col}: {len(non_null):,} non-null | parse_failures={failed}")
    print()


def validate_product_ints_and_zips(dataset_dir: Path) -> None:
    """Check if nullable product counts are whole integers and validate zip ranges."""
    products = pd.read_csv(dataset_dir / "olist_products_dataset.csv")
    print("=== 2. NULLABLE PRODUCT INTEGER CHECK ===")
    for col in ["product_name_lenght", "product_description_lenght", "product_photos_qty"]:
        s = products[col].dropna()
        fractional = int((s % 1 != 0).sum())
        print(f"  {col}: non_null={len(s):,} | fractional_values={fractional}")

    print("\n=== 3. ZIP CODE PREFIX BOUNDS ===")
    for filename, col in [
        ("olist_customers_dataset.csv", "customer_zip_code_prefix"),
        ("olist_sellers_dataset.csv", "seller_zip_code_prefix"),
        ("olist_geolocation_dataset.csv", "geolocation_zip_code_prefix"),
    ]:
        df = pd.read_csv(dataset_dir / filename)
        s = df[col]
        print(f"  {filename} -> {col}: min={s.min()} | max={s.max()} | negatives={(s < 0).sum()}")


if __name__ == "__main__":
    validate_timestamps(DATASET_DIR)
    validate_product_ints_and_zips(DATASET_DIR)
