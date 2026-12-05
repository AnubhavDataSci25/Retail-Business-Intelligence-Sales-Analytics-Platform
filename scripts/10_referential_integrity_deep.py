from pathlib import Path
import pandas as pd

DATASET_DIR = Path("dataset")


def main() -> None:
    orders = pd.read_csv(DATASET_DIR / "olist_orders_dataset.csv")
    items = pd.read_csv(DATASET_DIR / "olist_order_items_dataset.csv")
    payments = pd.read_csv(DATASET_DIR / "olist_order_payments_dataset.csv")

    orders_no_items = orders[~orders["order_id"].isin(items["order_id"])]
    print("=== 1. ORDERS WITHOUT ORDER_ITEMS BY STATUS ===")
    print(f"Total orders without items: {len(orders_no_items):,}")
    print(orders_no_items["order_status"].value_counts().to_string(), "\n")

    orders_no_pay = orders[~orders["order_id"].isin(payments["order_id"])]
    print("=== 2. ORDERS WITHOUT PAYMENTS ===")
    print(orders_no_pay[["order_id", "order_status", "order_purchase_timestamp"]].to_string(), "\n")

    item_totals = items.groupby("order_id", as_index=False).agg(
        item_price=("price", "sum"),
        freight=("freight_value", "sum"),
    )
    item_totals["item_plus_freight"] = (item_totals["item_price"] + item_totals["freight"]).round(2)

    pay_totals = payments.groupby("order_id", as_index=False).agg(
        payment_total=("payment_value", "sum")
    )
    pay_totals["payment_total"] = pay_totals["payment_total"].round(2)

    recon = item_totals.merge(pay_totals, on="order_id", how="inner")
    recon["diff"] = (recon["payment_total"] - recon["item_plus_freight"]).round(2)
    mismatch = recon[recon["diff"].abs() > 0.05]

    print("=== 3. ITEM+FREIGHT VS PAYMENT RECONCILIATION ===")
    print(f"Matched orders: {len(recon):,}")
    print(f"Exact/within-5c match: {len(recon) - len(mismatch):,}")
    print(f"Mismatch > R$0.05: {len(mismatch):,}")
    print(f"Total Item+Freight: {recon['item_plus_freight'].sum():,.2f}")
    print(f"Total Payment:      {recon['payment_total'].sum():,.2f}")


if __name__ == "__main__":
    main()
