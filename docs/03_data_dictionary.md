# Data Dictionary — Brazilian E-Commerce Public Dataset (Olist)

**Phase:** 2 — Data Acquisition & Understanding (Task 8)  
**Scope:** All 9 CSV files (`52` total columns) in `dataset/` (historical 2016–2018 data).

---

## 1. `olist_orders_dataset.csv` (99,441 rows | 8 columns)
*Core transactional hub. Grain: 1 row per order (`order_id`).*

| Column | Raw `dtype` | Nulls | Target SQL Type | Role | Business Definition |
|---|---|---|---|---|---|
| `order_id` | `object` | 0 (0.00%) | `VARCHAR(32)` | PK | Unique identifier of the order. |
| `customer_id` | `object` | 0 (0.00%) | `VARCHAR(32)` | FK | Order-level customer key referencing `customers.customer_id`. |
| `order_status` | `object` | 0 (0.00%) | `VARCHAR(20)` | Dimension | Order lifecycle status (e.g., `delivered`, `shipped`, `canceled`, `unavailable`). |
| `order_purchase_timestamp` | `object` | 0 (0.00%) | `TIMESTAMP` | Timestamp | Timestamp when the customer placed the order. |
| `order_approved_at` | `object` | 160 (0.16%) | `TIMESTAMP` | Timestamp | Timestamp when payment was approved. |
| `order_delivered_carrier_date` | `object` | 1,783 (1.79%) | `TIMESTAMP` | Timestamp | Timestamp when the seller handed the order to the logistics carrier. |
| `order_delivered_customer_date` | `object` | 2,965 (2.98%) | `TIMESTAMP` | Timestamp | Actual timestamp when the order was delivered to the customer. |
| `order_estimated_delivery_date` | `object` | 0 (0.00%) | `TIMESTAMP` | Timestamp | Promised/estimated delivery date shown to the customer at checkout. |

---

## 2. `olist_order_items_dataset.csv` (112,650 rows | 7 columns)
*Line-item detail. Grain: 1 row per item within an order (`order_id`, `order_item_id`).*

| Column | Raw `dtype` | Nulls | Target SQL Type | Role | Business Definition |
|---|---|---|---|---|---|
| `order_id` | `object` | 0 (0.00%) | `VARCHAR(32)` | PK, FK | Order identifier referencing `orders.order_id`. |
| `order_item_id` | `int64` | 0 (0.00%) | `INTEGER` | PK | Sequential item number within an order (`1, 2, 3...`). |
| `product_id` | `object` | 0 (0.00%) | `VARCHAR(32)` | FK | Product identifier referencing `products.product_id`. |
| `seller_id` | `object` | 0 (0.00%) | `VARCHAR(32)` | FK | Seller identifier referencing `sellers.seller_id`. |
| `shipping_limit_date` | `object` | 0 (0.00%) | `TIMESTAMP` | Timestamp | Seller's deadline to hand the item over to the logistics partner. |
| `price` | `float64` | 0 (0.00%) | `NUMERIC(10,2)` | Measure | Item unit price (BRL), excluding freight. |
| `freight_value` | `float64` | 0 (0.00%) | `NUMERIC(10,2)` | Measure | Item shipping/freight charge (BRL). |

---

## 3. `olist_customers_dataset.csv` (99,441 rows | 5 columns)
*Customer mapping & location. Grain: 1 row per `customer_id` (order-level customer key).*

| Column | Raw `dtype` | Nulls | Target SQL Type | Role | Business Definition |
|---|---|---|---|---|---|
| `customer_id` | `object` | 0 (0.00%) | `VARCHAR(32)` | PK | Order-specific customer key (1:1 with `orders`). |
| `customer_unique_id` | `object` | 0 (0.00%) | `VARCHAR(32)` | Dimension | Person-level unique customer ID (use for retention, repeat rate, and RFM). |
| `customer_zip_code_prefix` | `int64` | 0 (0.00%) | `VARCHAR(5)` | FK / Geo | First 5 digits of customer CEP zip code (zero-pad to 5 chars). |
| `customer_city` | `object` | 0 (0.00%) | `VARCHAR(64)` | Geo | Customer city name. |
| `customer_state` | `object` | 0 (0.00%) | `CHAR(2)` | Geo | Two-letter Brazilian state code (UF, e.g., `SP`, `RJ`). |

---

## 4. `olist_order_payments_dataset.csv` (103,886 rows | 5 columns)
*Payment transactions. Grain: 1 row per payment sequence per order (`order_id`, `payment_sequential`).*

| Column | Raw `dtype` | Nulls | Target SQL Type | Role | Business Definition |
|---|---|---|---|---|---|
| `order_id` | `object` | 0 (0.00%) | `VARCHAR(32)` | PK, FK | Order identifier referencing `orders.order_id`. |
| `payment_sequential` | `int64` | 0 (0.00%) | `INTEGER` | PK | Sequence number when an order is paid with multiple methods/vouchers. |
| `payment_type` | `object` | 0 (0.00%) | `VARCHAR(20)` | Dimension | Payment method (e.g., `credit_card`, `boleto`, `voucher`, `debit_card`). |
| `payment_installments` | `int64` | 0 (0.00%) | `INTEGER` | Measure | Number of installments chosen by the customer. |
| `payment_value` | `float64` | 0 (0.00%) | `NUMERIC(10,2)` | Measure | Transaction amount paid (BRL) for this payment sequence. |

---

## 5. `olist_order_reviews_dataset.csv` (99,224 rows | 7 columns)
*Customer satisfaction surveys. Grain: 1 row per (`review_id`, `order_id`).*

| Column | Raw `dtype` | Nulls | Target SQL Type | Role | Business Definition |
|---|---|---|---|---|---|
| `review_id` | `object` | 0 (0.00%) | `VARCHAR(32)` | PK | Survey review identifier (can repeat across multi-order reviews). |
| `order_id` | `object` | 0 (0.00%) | `VARCHAR(32)` | PK, FK | Order identifier referencing `orders.order_id`. |
| `review_score` | `int64` | 0 (0.00%) | `SMALLINT` | Measure | Customer satisfaction rating from 1 (worst) to 5 (best). |
| `review_comment_title` | `object` | 87,656 (88.34%) | `TEXT` | Text | Optional short review title in Portuguese. |
| `review_comment_message` | `object` | 58,247 (58.70%) | `TEXT` | Text | Optional free-text review comment in Portuguese. |
| `review_creation_date` | `object` | 0 (0.00%) | `TIMESTAMP` | Timestamp | Timestamp when the satisfaction survey was sent to the customer. |
| `review_answer_timestamp` | `object` | 0 (0.00%) | `TIMESTAMP` | Timestamp | Timestamp when the customer submitted the survey response. |

---

## 6. `olist_products_dataset.csv` (32,951 rows | 9 columns)
*Product catalog metadata. Grain: 1 row per `product_id`.*

| Column | Raw `dtype` | Nulls | Target SQL Type | Role | Business Definition |
|---|---|---|---|---|---|
| `product_id` | `object` | 0 (0.00%) | `VARCHAR(32)` | PK | Unique product identifier. |
| `product_category_name` | `object` | 610 (1.85%) | `VARCHAR(64)` | FK / Dim | Root product category in Portuguese. |
| `product_name_lenght` | `float64` | 610 (1.85%) | `INTEGER` | Attribute | Character count of product name (raw spelling `lenght`). |
| `product_description_lenght` | `float64` | 610 (1.85%) | `INTEGER` | Attribute | Character count of product description (raw spelling `lenght`). |
| `product_photos_qty` | `float64` | 610 (1.85%) | `INTEGER` | Attribute | Number of published product photos. |
| `product_weight_g` | `float64` | 2 (0.01%) | `NUMERIC(10,2)` | Attribute | Product weight in grams. |
| `product_length_cm` | `float64` | 2 (0.01%) | `NUMERIC(10,2)` | Attribute | Product length in centimeters. |
| `product_height_cm` | `float64` | 2 (0.01%) | `NUMERIC(10,2)` | Attribute | Product height in centimeters. |
| `product_width_cm` | `float64` | 2 (0.01%) | `NUMERIC(10,2)` | Attribute | Product width in centimeters. |

---

## 7. `olist_sellers_dataset.csv` (3,095 rows | 4 columns)
*Marketplace sellers. Grain: 1 row per `seller_id`.*

| Column | Raw `dtype` | Nulls | Target SQL Type | Role | Business Definition |
|---|---|---|---|---|---|
| `seller_id` | `object` | 0 (0.00%) | `VARCHAR(32)` | PK | Unique seller identifier. |
| `seller_zip_code_prefix` | `int64` | 0 (0.00%) | `VARCHAR(5)` | FK / Geo | First 5 digits of seller CEP zip code (zero-pad to 5 chars). |
| `seller_city` | `object` | 0 (0.00%) | `VARCHAR(64)` | Geo | Seller city name. |
| `seller_state` | `object` | 0 (0.00%) | `CHAR(2)` | Geo | Two-letter Brazilian state code (UF). |

---

## 8. `olist_geolocation_dataset.csv` (1,000,163 rows | 5 columns)
*Brazilian zip-prefix coordinates. Grain: Multiple coordinate samples per `geolocation_zip_code_prefix` (19,015 unique zip prefixes).*

| Column | Raw `dtype` | Nulls | Target SQL Type | Role | Business Definition |
|---|---|---|---|---|---|
| `geolocation_zip_code_prefix` | `int64` | 0 (0.00%) | `VARCHAR(5)` | Key / Geo | First 5 digits of Brazilian CEP zip code (zero-pad to 5 chars). |
| `geolocation_lat` | `float64` | 0 (0.00%) | `DOUBLE PRECISION` | Geo | Latitude coordinate. |
| `geolocation_lng` | `float64` | 0 (0.00%) | `DOUBLE PRECISION` | Geo | Longitude coordinate. |
| `geolocation_city` | `object` | 0 (0.00%) | `VARCHAR(64)` | Geo | City name associated with the zip prefix. |
| `geolocation_state` | `object` | 0 (0.00%) | `CHAR(2)` | Geo | Two-letter Brazilian state code (UF). |

---

## 9. `product_category_name_translation.csv` (71 rows | 2 columns)
*Category translation lookup. Grain: 1 row per `product_category_name`.*

| Column | Raw `dtype` | Nulls | Target SQL Type | Role | Business Definition |
|---|---|---|---|---|---|
| `product_category_name` | `object` | 0 (0.00%) | `VARCHAR(64)` | PK | Product category name in Portuguese. |
| `product_category_name_english` | `object` | 0 (0.00%) | `VARCHAR(64)` | Dimension | English translation of the category name. |
