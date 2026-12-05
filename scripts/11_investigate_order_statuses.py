from pathlib import Path
import pandas as pd

DATASET_DIR = Path("dataset")


def main() -> None:
    orders = pd.read_csv(DATASET_DIR / "olist_orders_dataset.csv")
    items = pd.read_csv(DATASET_DIR / "olist_order_items_dataset.csv")
    payments = pd.read_csv(DATASET_DIR / "olist_order_payments_dataset.csv")
    reviews = pd.read_csv(DATASET_DIR / "olist_order_reviews_dataset.csv")

    item_agg = items.groupby("order_id", as_index=False).agg(
        item_count=("order_item_id", "count"),
        item_price=("price", "sum"),
        freight_value=("freight_value", "sum"),
    )
    pay_agg = payments.groupby("order_id", as_index=False).agg(
        payment_value=("payment_value", "sum")
    )
    rev_agg = reviews.groupby("order_id", as_index=False).agg(
        avg_review_score=("review_score", "mean")
    )

    merged = (
        orders[["order_id", "order_status"]]
        .merge(item_agg, on="order_id", how="left")
        .merge(pay_agg, on="order_id", how="left")
        .merge(rev_agg, on="order_id", how="left")
    )

    summary = (
        merged.groupby("order_status")
        .agg(
            orders=("order_id", "count"),
            items=("item_count", "sum"),
            item_price=("item_price", "sum"),
            freight=("freight_value", "sum"),
            payment=("payment_value", "sum"),
            avg_review=("avg_review_score", "mean"),
        )
        .sort_values("orders", ascending=False)
    )

    print("=== ORDER_STATUS FINANCIAL & REVIEW BREAKDOWN ===")
    print(summary.round(2).to_string())


if __name__ == "__main__":
    main()
