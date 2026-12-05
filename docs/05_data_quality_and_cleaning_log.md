# Data Quality Report & Cleaning Decision Log

**Phase:** 3 — Data Quality Assessment & Cleaning (Task 9)  
**Pipeline Script:** `scripts/12_clean_datasets.py`  
**Raw Input:** `dataset/` (read-only)  
**Cleaned Output:** `data_cleaned/` (excluded from Git via `.gitignore`)

---

## 1. Executive Summary

Across all 9 Olist CSV files (`2016-09-04` to `2018-10-17`), core transactional integrity is strong (`0` orphan FKs across `orders`, `order_items`, `order_payments`, `order_reviews`, `customers`, `products`, and `sellers`, and `0` exact duplicates in 8 of 9 tables). However, several structural, formatting, and edge-case defects were identified and resolved using non-destructive, auditable transformations.

---

## 2. Data Quality Findings & Cleaning Decision Log

| # | Table | Issue Discovered (Empirical Evidence) | Decision & Transformation Applied | Business Justification |
|---|---|---|---|---|
| 1 | `orders` | `8` `delivered` orders lack `order_delivered_customer_date`; `14` lack `order_approved_at`; `2` lack `order_delivered_carrier_date`. | Retain all `99,441` orders; guard delivery-duration metrics with `NULL` checks. | Dropping delivered orders would undercount realized GMV; `NULL` guards prevent broken lead-time averages. |
| 2 | `orders` | `625` `canceled`, `609` `unavailable`, `1,107` `shipped`, `314` `invoiced`, `301` `processing`, `5` `created`, `2` `approved` orders. | Retain all rows and add `is_delivered` (`order_status == 'delivered'`). | Allows dashboards to report **Realized GMV** (`delivered`) while preserving **Cancellation & Unavailable Rates**. |
| 3 | `orders` | `1,359` orders have `carrier < approved`, `166` have `carrier < purchase`, `23` have `delivered < carrier` (`1,382` unique flagged orders). `0` have `delivered < purchase`. | Retain rows and add `has_timestamp_anomaly` boolean flag. | End-to-end delivery duration (`delivered - purchase`) is valid (`0` negatives); flagging protects stage-level SLA queries. |
| 4 | `order_items` | `price` (`0.85`–`6,735.00`) and `freight_value` (`0.00`–`409.68`, `383` zeros) have `0` negatives. | Round to 2 decimals and add `total_item_value = price + freight_value`. | `0` freight represents free-shipping promotions; precomputing `total_item_value` standardizes item-level GMV. |
| 5 | `order_payments` | `9` rows with `payment_value = 0.00`, `2` rows with `payment_installments = 0`. `1` delivered order (`bfbd0f9bdef84302105ad712db648a6c`) has no payment record. | Retain all `103,886` rows; round `payment_value` to 2 decimals. | Preserves exact payment-method audit trail; overall item+freight (`15,843,409.78`) vs. payment (`15,846,280.17`) reconciles within `0.018%`. |
| 6 | `order_reviews` | `2` blank strings in `review_comment_title` and `27` in `review_comment_message`. `review_id` alone is not unique (`98,410` vs `99,224`). | Convert whitespace-only strings to `NULL`; preserve composite key `(review_id, order_id)`. | Ensures accurate text-response counts and prevents PK violations in PostgreSQL. |
| 7 | `products` | Raw column typos (`product_name_lenght`, `product_description_lenght`); `610` products missing category/counts (`1,603` items = `179,535.28` BRL); `4` products with `product_weight_g = 0`. | Rename `lenght` -> `length`; fill `610` null categories with `'unknown'`; set `0g` weight to `NULL`; cast counts to nullable `Int64`. | Retaining the `610` products preserves `179,535.28` BRL of real sales; `0g` weight is physically invalid. |
| 8 | `category_translation` | `2` product categories (`pc_gamer`, `portateis_cozinha_e_preparadores_de_alimentos`) missing from raw translation CSV. | Append translations for both + `'unknown'` (`71` -> `74` rows). | Guarantees 100% category coverage without dropping products on join. |
| 9 | `customers` & `sellers` | Zip prefixes stored as `int64` (stripping leading zeros like `2285`, `7412`); `3` non-ASCII seller cities. | Zero-pad zips to 5-char strings; ASCII-fold + lowercase + strip city names; uppercase state codes. | Prevents geographic fragmentation and preserves valid Brazilian 5-digit CEP prefixes. |
| 10 | `geolocation` | `261,831` exact duplicates; `42` coordinates outside Brazil (`lat [-34, 6]`, `lng [-74, -34]`); up to `1,146` rows per zip prefix; `73,442` non-ASCII cities. | Remove exact duplicates & out-of-Brazil coordinates; normalize text/zips; aggregate to **1 row per `zip_code_prefix`** (`19,010` unique rows). | Eliminates the 1M-row join fan-out trap and ensures clean map coordinates within Brazil. |

---

## 3. Row-Count Summary (Raw vs. Cleaned)

| Dataset | Raw Rows | Cleaned Rows | Delta & Reason |
|---|---:|---:|---|
| `orders` | 99,441 | 99,441 | `0` (all retained, 2 flags added) |
| `order_items` | 112,650 | 112,650 | `0` (`total_item_value` added) |
| `order_payments` | 103,886 | 103,886 | `0` (rounded to 2 decimals) |
| `order_reviews` | 99,224 | 99,224 | `0` (29 blank comments -> `NULL`) |
| `customers` | 99,441 | 99,441 | `0` (zips & cities normalized) |
| `sellers` | 3,095 | 3,095 | `0` (zips & cities normalized) |
| `products` | 32,951 | 32,951 | `0` (typos fixed, `'unknown'` imputed) |
| `category_translation` | 71 | 74 | `+3` (`pc_gamer`, `portateis_cozinha...`, `unknown`) |
| `geolocation` | 1,000,163 | 19,010 | `-981,153` (deduplicated, Brazil-bounded, aggregated to 1 row/zip) |
