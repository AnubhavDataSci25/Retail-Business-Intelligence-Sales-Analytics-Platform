from pathlib import Path
import pandas as pd

CLEAN_DIR = Path("data_cleaned")


def main() -> None:
    orders = pd.read_csv(CLEAN_DIR / "olist_orders_cleaned.csv")
    items = pd.read_csv(CLEAN_DIR / "olist_order_items_cleaned.csv")
    payments = pd.read_csv(CLEAN_DIR / "olist_order_payments_cleaned.csv")
    reviews = pd.read_csv(CLEAN_DIR / "olist_order_reviews_cleaned.csv")
    customers = pd.read_csv(
        CLEAN_DIR / "olist_customers_cleaned.csv", dtype={"customer_zip_code_prefix": str}
    )
    sellers = pd.read_csv(
        CLEAN_DIR / "olist_sellers_cleaned.csv", dtype={"seller_zip_code_prefix": str}
    )
    products = pd.read_csv(CLEAN_DIR / "olist_products_cleaned.csv")
    trans = pd.read_csv(CLEAN_DIR / "product_category_name_translation_cleaned.csv")
    geo = pd.read_csv(
        CLEAN_DIR / "olist_geolocation_cleaned.csv", dtype={"geolocation_zip_code_prefix": str}
    )

    assert len(orders) == 99441 and orders["order_id"].is_unique
    assert len(items) == 112650 and len(items.drop_duplicates(["order_id", "order_item_id"])) == 112650
    assert len(payments) == 103886 and len(payments.drop_duplicates(["order_id", "payment_sequential"])) == 103886
    assert len(reviews) == 99224 and len(reviews.drop_duplicates(["review_id", "order_id"])) == 99224
    assert len(customers) == 99441 and customers["customer_id"].is_unique
    assert len(sellers) == 3095 and sellers["seller_id"].is_unique
    assert len(products) == 32951 and products["product_id"].is_unique
    assert len(trans) == 74 and trans["product_category_name"].is_unique
    assert len(geo) == 19010 and geo["geolocation_zip_code_prefix"].is_unique

    # Category coverage & product fixes
    assert products["product_category_name"].isna().sum() == 0
    assert set(products["product_category_name"]).issubset(set(trans["product_category_name"]))
    assert "product_name_length" in products.columns and "product_description_length" in products.columns
    assert (products["product_weight_g"] == 0).sum() == 0

    # Zip length & Brazil geo bounds
    assert (customers["customer_zip_code_prefix"].str.len() == 5).all()
    assert (sellers["seller_zip_code_prefix"].str.len() == 5).all()
    assert (geo["geolocation_zip_code_prefix"].str.len() == 5).all()
    assert geo["geolocation_lat"].between(-34.0, 6.0).all()
    assert geo["geolocation_lng"].between(-74.0, -34.0).all()

    # Blank review comments removed
    for col in ["review_comment_title", "review_comment_message"]:
        assert reviews[col].dropna().astype(str).str.strip().eq("").sum() == 0

    print("ALL PHASE 3 VALIDATION ASSERTIONS PASSED (9/9 CLEANED TABLES VERIFIED).")


if __name__ == "__main__":
    main()
