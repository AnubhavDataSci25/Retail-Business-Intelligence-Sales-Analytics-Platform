from pathlib import Path
import pandas as pd

DATASET_DIR = Path("dataset")


def check_fk(
    child_df: pd.DataFrame,
    child_col: str,
    parent_df: pd.DataFrame,
    parent_col: str,
    label: str,
) -> None:
    """Check referential coverage and orphan keys between child and parent columns."""
    child_vals = set(child_df[child_col].dropna().unique())
    parent_vals = set(parent_df[parent_col].dropna().unique())
    orphans = child_vals - parent_vals
    print(
        f"{label}: child_unique={len(child_vals):,} | "
        f"parent_unique={len(parent_vals):,} | orphans={len(orphans):,}"
    )
    if orphans and len(orphans) <= 10:
        print(f"  -> Orphan values: {sorted(orphans)}")


def main() -> None:
    orders = pd.read_csv(DATASET_DIR / "olist_orders_dataset.csv")
    items = pd.read_csv(DATASET_DIR / "olist_order_items_dataset.csv")
    payments = pd.read_csv(DATASET_DIR / "olist_order_payments_dataset.csv")
    reviews = pd.read_csv(DATASET_DIR / "olist_order_reviews_dataset.csv")
    customers = pd.read_csv(DATASET_DIR / "olist_customers_dataset.csv")
    products = pd.read_csv(DATASET_DIR / "olist_products_dataset.csv")
    sellers = pd.read_csv(DATASET_DIR / "olist_sellers_dataset.csv")
    geo = pd.read_csv(DATASET_DIR / "olist_geolocation_dataset.csv")
    trans = pd.read_csv(DATASET_DIR / "product_category_name_translation.csv")

    check_fk(orders, "customer_id", customers, "customer_id", "orders -> customers (customer_id)")
    check_fk(items, "order_id", orders, "order_id", "order_items -> orders (order_id)")
    check_fk(items, "product_id", products, "product_id", "order_items -> products (product_id)")
    check_fk(items, "seller_id", sellers, "seller_id", "order_items -> sellers (seller_id)")
    check_fk(payments, "order_id", orders, "order_id", "order_payments -> orders (order_id)")
    check_fk(reviews, "order_id", orders, "order_id", "order_reviews -> orders (order_id)")
    check_fk(products, "product_category_name", trans, "product_category_name", "products -> translation (category)")
    check_fk(customers, "customer_zip_code_prefix", geo, "geolocation_zip_code_prefix", "customers -> geolocation (zip)")
    check_fk(sellers, "seller_zip_code_prefix", geo, "geolocation_zip_code_prefix", "sellers -> geolocation (zip)")


if __name__ == "__main__":
    main()
