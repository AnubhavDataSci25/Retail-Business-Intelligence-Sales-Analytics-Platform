from pathlib import Path
import unicodedata
import pandas as pd

RAW_DIR = Path("dataset")
CLEAN_DIR = Path("data_cleaned")


def normalize_text(series: pd.Series) -> pd.Series:
    """Fold accents to ASCII, strip whitespace, and lowercase strings."""
    def _clean(val: object) -> object:
        if pd.isna(val):
            return pd.NA
        text = unicodedata.normalize("NFKD", str(val))
        ascii_text = text.encode("ascii", "ignore").decode("ascii")
        cleaned = ascii_text.strip().lower()
        return cleaned if cleaned else pd.NA

    return series.map(_clean)


def format_zip_prefix(series: pd.Series) -> pd.Series:
    """Zero-pad 5-digit Brazilian CEP zip prefixes as strings."""
    return series.astype(int).astype(str).str.zfill(5)


def clean_orders(raw_dir: Path, clean_dir: Path) -> None:
    df = pd.read_csv(raw_dir / "olist_orders_dataset.csv")
    ts_cols = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ]
    for col in ts_cols:
        df[col] = pd.to_datetime(df[col])

    df["is_delivered"] = df["order_status"] == "delivered"
    df["has_timestamp_anomaly"] = (
        (df["order_delivered_carrier_date"] < df["order_purchase_timestamp"]).fillna(False)
        | (df["order_delivered_customer_date"] < df["order_delivered_carrier_date"]).fillna(False)
        | (df["order_delivered_carrier_date"] < df["order_approved_at"]).fillna(False)
    )
    df.to_csv(clean_dir / "olist_orders_cleaned.csv", index=False)
    print(f"orders: {len(df):,} rows saved | delivered={df['is_delivered'].sum():,} | ts_anomalies={df['has_timestamp_anomaly'].sum():,}")


def clean_order_items(raw_dir: Path, clean_dir: Path) -> None:
    df = pd.read_csv(raw_dir / "olist_order_items_dataset.csv")
    df["shipping_limit_date"] = pd.to_datetime(df["shipping_limit_date"])
    df["price"] = df["price"].round(2)
    df["freight_value"] = df["freight_value"].round(2)
    df["total_item_value"] = (df["price"] + df["freight_value"]).round(2)
    df.to_csv(clean_dir / "olist_order_items_cleaned.csv", index=False)
    print(f"order_items: {len(df):,} rows saved")


def clean_order_payments(raw_dir: Path, clean_dir: Path) -> None:
    df = pd.read_csv(raw_dir / "olist_order_payments_dataset.csv")
    df["payment_value"] = df["payment_value"].round(2)
    df.to_csv(clean_dir / "olist_order_payments_cleaned.csv", index=False)
    print(f"order_payments: {len(df):,} rows saved")


def clean_order_reviews(raw_dir: Path, clean_dir: Path) -> None:
    df = pd.read_csv(raw_dir / "olist_order_reviews_dataset.csv")
    df["review_creation_date"] = pd.to_datetime(df["review_creation_date"])
    df["review_answer_timestamp"] = pd.to_datetime(df["review_answer_timestamp"])
    for col in ["review_comment_title", "review_comment_message"]:
        stripped = df[col].astype("string").str.strip()
        df[col] = stripped.replace("", pd.NA)
    df.to_csv(clean_dir / "olist_order_reviews_cleaned.csv", index=False)
    print(f"order_reviews: {len(df):,} rows saved")


def clean_customers(raw_dir: Path, clean_dir: Path) -> None:
    df = pd.read_csv(raw_dir / "olist_customers_dataset.csv")
    df["customer_zip_code_prefix"] = format_zip_prefix(df["customer_zip_code_prefix"])
    df["customer_city"] = normalize_text(df["customer_city"])
    df["customer_state"] = df["customer_state"].str.strip().str.upper()
    df.to_csv(clean_dir / "olist_customers_cleaned.csv", index=False)
    print(f"customers: {len(df):,} rows saved")


def clean_sellers(raw_dir: Path, clean_dir: Path) -> None:
    df = pd.read_csv(raw_dir / "olist_sellers_dataset.csv")
    df["seller_zip_code_prefix"] = format_zip_prefix(df["seller_zip_code_prefix"])
    df["seller_city"] = normalize_text(df["seller_city"])
    df["seller_state"] = df["seller_state"].str.strip().str.upper()
    df.to_csv(clean_dir / "olist_sellers_cleaned.csv", index=False)
    print(f"sellers: {len(df):,} rows saved")


def clean_products_and_translations(raw_dir: Path, clean_dir: Path) -> None:
    prod = pd.read_csv(raw_dir / "olist_products_dataset.csv")
    prod = prod.rename(columns={
        "product_name_lenght": "product_name_length",
        "product_description_lenght": "product_description_length",
    })
    prod["product_category_name"] = prod["product_category_name"].fillna("unknown")
    prod.loc[prod["product_weight_g"] == 0, "product_weight_g"] = pd.NA
    for col in ["product_name_length", "product_description_length", "product_photos_qty"]:
        prod[col] = prod[col].astype("Int64")
    prod.to_csv(clean_dir / "olist_products_cleaned.csv", index=False)

    trans = pd.read_csv(raw_dir / "product_category_name_translation.csv")
    extra_rows = pd.DataFrame([
        {"product_category_name": "pc_gamer", "product_category_name_english": "pc_gamer"},
        {
            "product_category_name": "portateis_cozinha_e_preparadores_de_alimentos",
            "product_category_name_english": "kitchen_portable_appliances_and_food_preparers",
        },
        {"product_category_name": "unknown", "product_category_name_english": "unknown"},
    ])
    trans = pd.concat([trans, extra_rows], ignore_index=True).drop_duplicates(
        subset=["product_category_name"]
    )
    trans.to_csv(clean_dir / "product_category_name_translation_cleaned.csv", index=False)
    print(f"products: {len(prod):,} rows saved | translations: {len(trans):,} rows saved")


def clean_geolocation(raw_dir: Path, clean_dir: Path) -> None:
    geo = pd.read_csv(raw_dir / "olist_geolocation_dataset.csv")
    raw_count = len(geo)
    geo = geo.drop_duplicates()
    in_brazil = (
        geo["geolocation_lat"].between(-34.0, 6.0)
        & geo["geolocation_lng"].between(-74.0, -34.0)
    )
    geo = geo[in_brazil].copy()
    geo["geolocation_zip_code_prefix"] = format_zip_prefix(geo["geolocation_zip_code_prefix"])
    geo["geolocation_city"] = normalize_text(geo["geolocation_city"])
    geo["geolocation_state"] = geo["geolocation_state"].str.strip().str.upper()

    geo_agg = (
        geo.groupby("geolocation_zip_code_prefix", as_index=False)
        .agg(
            geolocation_lat=("geolocation_lat", "median"),
            geolocation_lng=("geolocation_lng", "median"),
            geolocation_city=("geolocation_city", lambda s: s.mode().iat[0] if not s.mode().empty else s.iloc[0]),
            geolocation_state=("geolocation_state", lambda s: s.mode().iat[0] if not s.mode().empty else s.iloc[0]),
        )
    )
    geo_agg.to_csv(clean_dir / "olist_geolocation_cleaned.csv", index=False)
    print(f"geolocation: {raw_count:,} raw -> {len(geo_agg):,} unique zip rows saved")


def main() -> None:
    if not RAW_DIR.exists():
        raise FileNotFoundError(f"Raw dataset directory not found: {RAW_DIR.resolve()}")
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)

    clean_orders(RAW_DIR, CLEAN_DIR)
    clean_order_items(RAW_DIR, CLEAN_DIR)
    clean_order_payments(RAW_DIR, CLEAN_DIR)
    clean_order_reviews(RAW_DIR, CLEAN_DIR)
    clean_customers(RAW_DIR, CLEAN_DIR)
    clean_sellers(RAW_DIR, CLEAN_DIR)
    clean_products_and_translations(RAW_DIR, CLEAN_DIR)
    clean_geolocation(RAW_DIR, CLEAN_DIR)
    print(f"\nAll cleaned datasets written to '{CLEAN_DIR}/'.")


if __name__ == "__main__":
    main()
