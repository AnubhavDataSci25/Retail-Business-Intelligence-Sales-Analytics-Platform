from pathlib import Path
import pandas as pd

DATASET_DIR = Path("dataset")


def analyze_order_nulls(orders: pd.DataFrame) -> None:
    """Break down missing order timestamps by order_status."""
    print("=== 1. ORDERS MISSING TIMESTAMPS BY ORDER_STATUS ===")
    ts_cols = [
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
    ]
    null_flags = orders[ts_cols].isna()
    null_flags["order_status"] = orders["order_status"]
    summary = null_flags.groupby("order_status").agg(
        total_orders=("order_approved_at", "size"),
        null_approved=("order_approved_at", "sum"),
        null_carrier=("order_delivered_carrier_date", "sum"),
        null_delivered=("order_delivered_customer_date", "sum"),
    )
    print(summary.to_string(), "\n")


def analyze_product_nulls(products: pd.DataFrame, items: pd.DataFrame) -> None:
    """Check overlap of missing product metadata and impact on order_items."""
    print("=== 2. PRODUCTS MISSING METADATA & SALES IMPACT ===")
    no_cat = products[products["product_category_name"].isna()]
    no_dim = products[products["product_weight_g"].isna()]

    no_cat_items = items[items["product_id"].isin(no_cat["product_id"])]
    no_dim_items = items[items["product_id"].isin(no_dim["product_id"])]

    print(
        f"Products missing category: {len(no_cat):,} | "
        f"Also missing photos_qty: {no_cat['product_photos_qty'].isna().sum():,}"
    )
    print(
        f"  -> Appear in order_items: {len(no_cat_items):,} rows | "
        f"Total item price: {no_cat_items['price'].sum():,.2f}"
    )
    print(f"Products missing weight/dimensions: {len(no_dim):,}")
    print(
        f"  -> Appear in order_items: {len(no_dim_items):,} rows | "
        f"Total item price: {no_dim_items['price'].sum():,.2f}\n"
    )


def check_blank_strings(dataset_dir: Path) -> None:
    """Detect whitespace-only strings in object columns."""
    print("=== 3. WHITESPACE-ONLY STRING CHECK ===")
    found = False
    for csv_path in sorted(dataset_dir.glob("*.csv")):
        df = pd.read_csv(csv_path)
        for col in df.select_dtypes(include="object").columns:
            blank_cnt = df[col].dropna().astype(str).str.strip().eq("").sum()
            if blank_cnt > 0:
                found = True
                print(f"  {csv_path.name} -> {col}: {blank_cnt:,} blank strings")
    if not found:
        print("  No whitespace-only strings found across any table.")


def main() -> None:
    orders = pd.read_csv(DATASET_DIR / "olist_orders_dataset.csv")
    products = pd.read_csv(DATASET_DIR / "olist_products_dataset.csv")
    items = pd.read_csv(DATASET_DIR / "olist_order_items_dataset.csv")

    analyze_order_nulls(orders)
    analyze_product_nulls(products, items)
    check_blank_strings(DATASET_DIR)


if __name__ == "__main__":
    main()
