from pathlib import Path
import pandas as pd

DATASET_DIR = Path("dataset")

KEY_CANDIDATES = {
    "olist_orders_dataset.csv": [["order_id"]],
    "olist_order_items_dataset.csv": [["order_id"], ["order_id", "order_item_id"]],
    "olist_order_payments_dataset.csv": [["order_id"], ["order_id", "payment_sequential"]],
    "olist_order_reviews_dataset.csv": [["review_id"], ["review_id", "order_id"]],
    "olist_customers_dataset.csv": [["customer_id"], ["customer_unique_id"]],
    "olist_products_dataset.csv": [["product_id"]],
    "olist_sellers_dataset.csv": [["seller_id"]],
    "olist_geolocation_dataset.csv": [["geolocation_zip_code_prefix"]],
    "product_category_name_translation.csv": [["product_category_name"]],
}


def check_candidate_keys(dataset_dir: Path) -> None:
    """Verify uniqueness of candidate primary and composite keys."""
    for filename, key_lists in KEY_CANDIDATES.items():
        df = pd.read_csv(dataset_dir / filename)
        total_rows = len(df)
        print(f"=== {filename} ({total_rows:,} rows) ===")
        for cols in key_lists:
            unique_count = len(df.drop_duplicates(subset=cols))
            is_unique = unique_count == total_rows
            print(f"  Key {cols}: {unique_count:,} unique | PK valid: {is_unique}")
        print()


if __name__ == "__main__":
    check_candidate_keys(DATASET_DIR)
