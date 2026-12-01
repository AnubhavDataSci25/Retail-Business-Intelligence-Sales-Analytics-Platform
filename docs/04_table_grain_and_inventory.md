# Data Inventory, Table Grain & Anti-Duplication Rules

**Phase:** 2 — Data Acquisition & Understanding (Task 9)  
**Source:** Brazilian E-Commerce Public Dataset by Olist (`dataset/`, 2016–2018 historical data)

---

## 1. Consolidated Raw Data Inventory & Table Grain

| # | Table / File | Rows | Cols | Verified Primary Key | What One Row Represents (Table Grain) |
|---|---|---|---|---|---|
| 1 | `olist_orders_dataset.csv` | 99,441 | 8 | `(order_id)` | **1 order** placed on the marketplace. |
| 2 | `olist_order_items_dataset.csv` | 112,650 | 7 | `(order_id, order_item_id)` | **1 line item** within an order (an order with 3 items has 3 rows). |
| 3 | `olist_customers_dataset.csv` | 99,441 | 5 | `(customer_id)` | **1 order-level customer key** (`customer_unique_id` has 96,096 unique people). |
| 4 | `olist_order_payments_dataset.csv` | 103,886 | 5 | `(order_id, payment_sequential)` | **1 payment record/sequence** for an order (split payments/vouchers create multiple rows). |
| 5 | `olist_order_reviews_dataset.csv` | 99,224 | 7 | `(review_id, order_id)` | **1 review-order pair** (a single `review_id` can cover multiple orders). |
| 6 | `olist_products_dataset.csv` | 32,951 | 9 | `(product_id)` | **1 unique product** in the catalog. |
| 7 | `olist_sellers_dataset.csv` | 3,095 | 4 | `(seller_id)` | **1 unique seller** on the marketplace. |
| 8 | `olist_geolocation_dataset.csv` | 1,000,163 | 5 | *None (multi-row per zip)* | **1 coordinate sample** for a 5-digit CEP zip prefix (19,015 unique prefixes). |
| 9 | `product_category_name_translation.csv` | 71 | 2 | `(product_category_name)` | **1 category translation** from Portuguese to English. |

---

## 2. Metric-to-Grain Mapping (Preventing Double Counting)

| Metric / KPI | Correct Source Grain | Safe Calculation Rule |
|---|---|---|
| **Total Orders** | `orders` (`order_id`) | `COUNT(DISTINCT order_id)` on `orders` (filtered by `order_status` as needed). |
| **Unique Customers** | `customers` (`customer_unique_id`) | `COUNT(DISTINCT customer_unique_id)` — **never** count `customer_id` as unique people. |
| **Product Revenue (Item Sales)** | `order_items` (`order_id, order_item_id`) | `SUM(price)` from `order_items` — **never** join directly to `order_payments` or `order_reviews` without pre-aggregating. |
| **Freight Revenue** | `order_items` (`order_id, order_item_id`) | `SUM(freight_value)` from `order_items`. |
| **GMV (Gross Merchandise Value)** | `order_items` or `order_payments` | Item-level: `SUM(price + freight_value)` from `order_items`; Payment-level: `SUM(payment_value)` from `order_payments` (reconcile differences in Phase 3/5). |
| **Total Payment Value** | `order_payments` (`order_id, payment_sequential`) | `SUM(payment_value)` at payment grain (or pre-aggregated per `order_id` before joining to `orders`). |
| **Average Order Value (AOV)** | `orders` (`order_id`) | `Total GMV / COUNT(DISTINCT order_id)` (using consistent order-status scope). |
| **Delivery Lead Time / On-Time Rate** | `orders` (`order_id`) | Computed at order grain using `order_purchase_timestamp`, `order_delivered_customer_date`, and `order_estimated_delivery_date`. |
| **Average Review Score** | `order_reviews` (`review_id, order_id`) | Aggregated at `order_id` grain (or `review_id, order_id` grain) **before** joining to `order_items`. |

---

## 3. Mandatory Anti-Duplication Join Rules

1. **Never join `order_items` directly to `order_payments`:** Both are `1:N` children of `orders`. Joining them directly creates a Cartesian product per order (`items × payment_sequences`), inflating both `price` and `payment_value`. Always aggregate `order_payments` to `order_id` first (via CTE or subquery) or keep them in separate fact tables.
2. **Never join `order_items` directly to `order_reviews` without aggregating:** An order can have multiple items and/or multiple reviews. Aggregate `order_reviews` to `order_id` (e.g., `AVG(review_score)` or latest review) before joining to item-level data.
3. **Never join `customers` or `sellers` directly to raw `geolocation`:** `geolocation` has 1,000,163 rows for 19,015 unique zip prefixes. Joining directly multiplies customer/seller rows by dozens or hundreds. Always deduplicate/aggregate `geolocation` to 1 row per `geolocation_zip_code_prefix` (e.g., median/mean `lat`/`lng`) first.
4. **Always `LEFT JOIN` `product_category_name_translation`:** 2 categories (`pc_gamer`, `portateis_cozinha_e_preparadores_de_alimentos`) and 610 null-category products are absent from the translation file. An `INNER JOIN` would silently drop valid sales.
