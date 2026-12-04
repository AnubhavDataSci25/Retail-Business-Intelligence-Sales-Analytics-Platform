from pathlib import Path
import pandas as pd

DATASET_DIR = Path("dataset")


def main() -> None:
    orders = pd.read_csv(DATASET_DIR / "olist_orders_dataset.csv")
    reviews = pd.read_csv(DATASET_DIR / "olist_order_reviews_dataset.csv")

    order_ts = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ]
    for col in order_ts:
        orders[col] = pd.to_datetime(orders[col])

    for col in ["review_creation_date", "review_answer_timestamp"]:
        reviews[col] = pd.to_datetime(reviews[col])

    print("=== 1. ORDER PURCHASE DATE RANGE ===")
    print(f"  Min: {orders['order_purchase_timestamp'].min()}")
    print(f"  Max: {orders['order_purchase_timestamp'].max()}\n")

    print("=== 2. CHRONOLOGICAL SEQUENCE ANOMALIES ===")
    checks = [
        ("approved < purchase", orders["order_approved_at"] < orders["order_purchase_timestamp"]),
        ("carrier < approved", orders["order_delivered_carrier_date"] < orders["order_approved_at"]),
        ("carrier < purchase", orders["order_delivered_carrier_date"] < orders["order_purchase_timestamp"]),
        ("delivered < carrier", orders["order_delivered_customer_date"] < orders["order_delivered_carrier_date"]),
        ("delivered < purchase", orders["order_delivered_customer_date"] < orders["order_purchase_timestamp"]),
        ("estimated < purchase", orders["order_estimated_delivery_date"] < orders["order_purchase_timestamp"]),
    ]
    for label, mask in checks:
        print(f"  {label}: {int(mask.fillna(False).sum()):,}")

    rev_inv = int((reviews["review_answer_timestamp"] < reviews["review_creation_date"]).sum())
    print(f"  review_answer < review_creation: {rev_inv:,}")


if __name__ == "__main__":
    main()
