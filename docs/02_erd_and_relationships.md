# Entity Relationship Diagram (ERD) & Relationship Documentation

**Phase:** 2 — Data Acquisition & Understanding (Task 7)  
**Source:** Brazilian E-Commerce Public Dataset by Olist (2016–2018)

---

## 1. Entity Relationship Diagram

```mermaid
erDiagram
    ORDERS ||--|| CUSTOMERS : "placed_by (customer_id)"
    ORDERS ||--o{ ORDER_ITEMS : "contains (order_id)"
    ORDERS ||--o{ ORDER_PAYMENTS : "paid_via (order_id)"
    ORDERS ||--o{ ORDER_REVIEWS : "reviewed_by (order_id)"
    PRODUCTS ||--o{ ORDER_ITEMS : "ordered_as (product_id)"
    SELLERS ||--o{ ORDER_ITEMS : "fulfilled_by (seller_id)"
    PRODUCT_CATEGORY_TRANSLATION ||--o{ PRODUCTS : "translates (product_category_name)"
    GEOLOCATION ||--o{ CUSTOMERS : "locates (zip_code_prefix)"
    GEOLOCATION ||--o{ SELLERS : "locates (zip_code_prefix)"

    ORDERS {
        string order_id PK
        string customer_id FK
        string order_status
        timestamp order_purchase_timestamp
        timestamp order_approved_at
        timestamp order_delivered_carrier_date
        timestamp order_delivered_customer_date
        timestamp order_estimated_delivery_date
    }

    CUSTOMERS {
        string customer_id PK
        string customer_unique_id
        string customer_zip_code_prefix FK
        string customer_city
        string customer_state
    }

    ORDER_ITEMS {
        string order_id PK,FK
        int order_item_id PK
        string product_id FK
        string seller_id FK
        timestamp shipping_limit_date
        float price
        float freight_value
    }

    ORDER_PAYMENTS {
        string order_id PK,FK
        int payment_sequential PK
        string payment_type
        int payment_installments
        float payment_value
    }

    ORDER_REVIEWS {
        string review_id PK
        string order_id PK,FK
        int review_score
        string review_comment_title
        string review_comment_message
        timestamp review_creation_date
        timestamp review_answer_timestamp
    }

    PRODUCTS {
        string product_id PK
        string product_category_name FK
        float product_name_lenght
        float product_description_lenght
        float product_photos_qty
        float product_weight_g
        float product_length_cm
        float product_height_cm
        float product_width_cm
    }

    SELLERS {
        string seller_id PK
        string seller_zip_code_prefix FK
        string seller_city
        string seller_state
    }

    PRODUCT_CATEGORY_TRANSLATION {
        string product_category_name PK
        string product_category_name_english
    }

    GEOLOCATION {
        string geolocation_zip_code_prefix
        float geolocation_lat
        float geolocation_lng
        string geolocation_city
        string geolocation_state
    }
```

---

## 2. Verified Relationship & Join Matrix

| Parent Table | Child Table | Join Key(s) | Empirical Cardinality | Orphan Keys Observed | Recommended SQL Join & Handling |
|---|---|---|---|---|---|
| `customers` | `orders` | `customer_id` | 1 : 1 (`99,441` = `99,441`) | 0 | `INNER JOIN` or `LEFT JOIN`; use `customer_unique_id` for person-level retention/RFM (`96,096` unique people). |
| `orders` | `order_items` | `order_id` | 1 : N (`98,666` orders have items) | 0 | `LEFT JOIN` from `orders` when counting all orders; `INNER JOIN` when analyzing fulfilled/item-level GMV. |
| `orders` | `order_payments` | `order_id` | 1 : N (`99,440` orders have payments) | 0 | Aggregate `order_payments` by `order_id` **before** joining to `order_items` to prevent fan-out duplication. |
| `orders` | `order_reviews` | `order_id` | 1 : N (`98,673` orders have reviews) | 0 | `LEFT JOIN`; note `order_reviews` PK is composite `(review_id, order_id)` because `review_id` repeats across multi-order reviews. |
| `products` | `order_items` | `product_id` | 1 : N (`32,951` products) | 0 | `INNER JOIN` / `LEFT JOIN` on `product_id`. |
| `sellers` | `order_items` | `seller_id` | 1 : N (`3,095` sellers) | 0 | `INNER JOIN` / `LEFT JOIN` on `seller_id`. |
| `product_category_name_translation` | `products` | `product_category_name` | 1 : N (`71` mapped, `73` in products) | 2 (`pc_gamer`, `portateis_cozinha_e_preparadores_de_alimentos`) + 610 nulls | **Must use `LEFT JOIN`**; add missing English translations and label nulls as `'unknown'` in Phase 3. |
| `geolocation` | `customers` | `geolocation_zip_code_prefix` = `customer_zip_code_prefix` | M : N raw (`19,015` unique zips in `1,000,163` rows) | 157 customer zips | **Aggregate `geolocation` to 1 row per `zip_code_prefix` first**, then `LEFT JOIN` on zero-padded 5-char zip. |
| `geolocation` | `sellers` | `geolocation_zip_code_prefix` = `seller_zip_code_prefix` | M : N raw | 7 seller zips | **Aggregate `geolocation` to 1 row per `zip_code_prefix` first**, then `LEFT JOIN` on zero-padded 5-char zip. |
