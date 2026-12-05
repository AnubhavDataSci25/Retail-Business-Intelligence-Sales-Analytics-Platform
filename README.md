# Retail Business Intelligence & Sales Analytics Platform

An end-to-end, production-oriented Business Intelligence and Sales Analytics Platform built on the **Brazilian E-Commerce Public Dataset by Olist** using **Python, PostgreSQL, Plotly, and Dash**.

> **Dataset Disclosure:** This project uses historical Brazilian e-commerce transactional data primarily covering **2016–2018**. All metrics, KPIs, and insights reflect this historical period. Raw CSV files are stored locally in `dataset/` and excluded from version control via `.gitignore`.

---

## Business Problem & Objectives

A multi-seller e-commerce marketplace generates transactional data across orders, items, customers, products, sellers, payments, reviews, and geolocation. Without a unified analytical warehouse and interactive BI layer, leadership lacks visibility into:

- **Sales & Revenue Performance:** GMV, product revenue, freight, AOV, and temporal trends.
- **Product & Category Performance:** Top-performing and underperforming categories.
- **Customer Behaviour & Retention:** RFM segmentation, repeat purchase rate, and cohort retention.
- **Seller & Logistics Operations:** Fulfillment lead times, on-time delivery rate, freight burden, and delayed orders.
- **Payment Preferences & Geographic Distribution:** Payment mix, installments, and state/city sales concentration.
- **Customer Satisfaction:** Review score distributions and the impact of delivery delays on ratings.

---

## Technology Stack

- **Data Analysis:** Python, Pandas, NumPy, Jupyter Notebook
- **Database & SQL:** PostgreSQL (CTEs, Window Functions, Analytical Views, Star Schema)
- **Visualization & Dashboard:** Plotly, Plotly Express, Plotly Graph Objects, Dash, Dash Bootstrap Components
- **Application & Deployment:** Modular Python / Flask architecture, environment variables, logging, Git/GitHub, Docker

*(Note: All calculations, KPIs, and visualizations are implemented in SQL and Python/Plotly/Dash—no Power BI or DAX.)*

---

## Project Roadmap (10 Phases)

- [x] **Phase 1:** Business Understanding & Problem Definition *(Completed — Scope, stakeholders, and objectives aligned)*
- [x] **Phase 2:** Data Acquisition & Understanding *(Completed — All 9 CSVs inventoried, keys/relationships verified, ERD & Data Dictionary documented)*
- [x] **Phase 3:** Data Quality Assessment & Cleaning *(Completed — All 9 datasets audited, cleaned to `data_cleaned/`, and validated)*
- [ ] **Phase 4:** Database Design & SQL Implementation *(Pending Approval)*
- [ ] **Phase 4:** Database Design & SQL Implementation
- [ ] **Phase 5:** Exploratory Data Analysis (EDA)
- [ ] **Phase 6:** Advanced Business & Customer Analytics
- [ ] **Phase 7:** Analytical Data Architecture & KPI Development
- [ ] **Phase 8:** Interactive Dashboard Development (Plotly & Dash — 5 Pages)
- [ ] **Phase 9:** Application Testing, Deployment & Business Insights
- [ ] **Phase 10:** GitHub Documentation & Resume Preparation

---

## Dataset Source

- **Dataset:** Brazilian E-Commerce Public Dataset by Olist (~100,000 orders across 9 relational CSV files)
- **Kaggle:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- **GitHub Reference:** https://github.com/spdrio/Brazilian-E-Commerce-Public-Dataset-by-Olist

To run locally, place all 9 Olist CSV files inside the `dataset/` directory (ignored by Git).

---

## Repository Structure

```text
.
├── dataset/               # Raw Olist CSV files (ignored by .gitignore)
├── data_cleaned/          # Cleaned & validated CSVs (ignored by .gitignore)
├── docs/                  # Architecture, ERD, Data Dictionary, Grain & Quality Logs
├── scripts/               # Modular Python inspection, cleaning & validation scripts
├── .gitignore             # Excludes dataset/, data_cleaned/, .env, venv, temp files
├── PROJECT_PROGRESS.md    # Live phase-by-phase progress & decision log
└── README.md              # Project overview, roadmap, and documentation
```
