from pathlib import Path
import pandas as pd

DATASET_DIR = Path("dataset")


def summarize_numeric(df: pd.DataFrame, cols: list[str], title: str) -> None:
    """Print quantiles and zero/negative counts for numeric columns."""
    print(f"=== {title} ===")
    stats = df[cols].quantile([0.0, 0.01, 0.5, 0.99, 1.0]).T
    stats.columns = ["min", "p01", "median", "p99", "max"]
    stats["zero_cnt"] = [int((df[c] == 0).sum()) for c in cols]
    stats["neg_cnt"] = [int((df[c] < 0).sum()) for c in cols]
    print(stats.round(2).to_string(), "\n")


def main() -> None:
    items = pd.read_csv(DATASET_DIR / "olist_order_items_dataset.csv")
    payments = pd.read_csv(DATASET_DIR / "olist_order_payments_dataset.csv")
    reviews = pd.read_csv(DATASET_DIR / "olist_order_reviews_dataset.csv")
    products = pd.read_csv(DATASET_DIR / "olist_products_dataset.csv")
    geo = pd.read_csv(DATASET_DIR / "olist_geolocation_dataset.csv")

    summarize_numeric(items, ["price", "freight_value"], "1. ORDER ITEMS")
    summarize_numeric(payments, ["payment_installments", "payment_value"], "2. ORDER PAYMENTS")
    summarize_numeric(reviews, ["review_score"], "3. ORDER REVIEWS")
    summarize_numeric(
        products,
        ["product_weight_g", "product_length_cm", "product_height_cm", "product_width_cm"],
        "4. PRODUCTS",
    )

    print("=== 5. GEOLOCATION BRAZIL BOUNDING-BOX CHECK ===")
    # Brazil approximate bounds: lat [-34, 6], lng [-74, -34]
    outside_brazil = geo[
        (geo["geolocation_lat"] < -34)
        | (geo["geolocation_lat"] > 6)
        | (geo["geolocation_lng"] < -74)
        | (geo["geolocation_lng"] > -34)
    ]
    print(f"  Total geo rows: {len(geo):,} | Outside Brazil bounds: {len(outside_brazil):,}")


if __name__ == "__main__":
    main()
