# Project Progress Tracker — Retail Business Intelligence & Sales Analytics Platform

**Last Updated:** 2026-12-06  
**Current Phase:** Phase 4 — Database Design & SQL Implementation  
**Current Task:** Task 1 — Create PostgreSQL database & configure connection *(In Progress)*  
**Validation Status:** Phase 3 Complete | Phase 4 Initiated  
**Next Approved Task:** Phase 4, Task 1 — Verify PostgreSQL server/drivers and create the `olist_bi` database

---

## Phase 1: Business Understanding & Problem Definition — [CLOSED / APPROVED TO PROCEED]
- High-level business scenario, stakeholders, business objectives, and scope aligned.
- User explicitly authorized moving to Phase 2 and creating `README.md`.

---

## Phase 2: Data Acquisition & Understanding — [COMPLETED]

### Completed Tasks
1. **Verify/Download all dataset files** — Confirmed all 9 Olist CSV files are present in `dataset/`.
2. **Organize raw data** — Raw data isolated in `dataset/` and excluded from GitHub via `.gitignore`.
3. **Inspect dimensions and columns** — Executed `scripts/01_inspect_dimensions.py` across all 9 CSVs; verified exact row/column counts and column names.
4. **Examine data types** — Executed `scripts/02_inspect_dtypes.py` across all 9 CSVs; documented inferred Pandas `dtypes`, null counts, and null percentages.
5. **Identify keys (primary & foreign)** — Executed `scripts/03_check_keys.py`; verified single/composite PKs across all 9 tables (discovered `review_id` is not unique alone, `['review_id', 'order_id']` is unique; `geolocation` has 19,015 unique zip prefixes across 1,000,163 rows; 96,096 unique customers across 99,441 orders).
6. **Investigate relationships** — Executed `scripts/04_check_relationships.py`; verified 0 orphans on all core transactional FKs, discovered 2 unmapped categories (`pc_gamer`, `portateis_cozinha_e_preparadores_de_alimentos`), 157 customer zip orphans, and 7 seller zip orphans.
7. **Build Entity Relationship Diagram (ERD)** — Created `docs/02_erd_and_relationships.md` with Mermaid `erDiagram` and verified join/cardinality matrix.
8. **Create data dictionary** — Created `docs/03_data_dictionary.md` documenting all 52 columns across all 9 tables with raw dtypes, null counts, target SQL types, and business definitions.
9. **Document table grain** — Created `docs/04_table_grain_and_inventory.md` with consolidated inventory, table grain, metric-to-grain mapping, and anti-duplication join rules.

### Pending Tasks
- *(None — Phase 2 complete)*

---

## Phase 3: Data Quality Assessment & Cleaning — [COMPLETED]

### Completed Tasks
1. **Missing-value analysis** — Executed `scripts/05_missing_value_analysis.py`; reconciled all order timestamp nulls by `order_status` (found 8 `delivered` orders missing delivery date and 6 `canceled` orders with delivery dates), confirmed 610 null-category products account for 1,603 items (`179,535.28` item price), and found 29 whitespace-only review comments.
2. **Duplicate detection** — Executed `scripts/06_duplicate_detection.py`; confirmed 0 exact duplicates in 8/9 tables, 261,831 exact duplicates in `geolocation` (max 1,146 rows per zip), and 3 `sellers` + 73,442 `geolocation` non-ASCII city names.
3. **Data type validation** — Executed `scripts/07_validate_dtypes.py`; confirmed 0 timestamp parse failures across all 8 datetime columns, 0 fractional values in nullable product count columns, and valid 5-digit zip bounds (`1001`–`99990`).
4. **Outlier investigation** — Executed `scripts/08_outlier_investigation.py`; confirmed 0 negative values across all numeric columns, 383 zero-freight items (free shipping), 2 zero-installment & 9 zero-value payments, 4 zero-weight products, and 42 geolocation coordinates outside Brazil's bounding box.
5. **Date validation** — Executed `scripts/09_date_validation.py`; confirmed purchase range `2016-09-04` to `2018-10-17`, 0 negative end-to-end delivery times (`delivered < purchase`), 0 `approved < purchase`, 1,359 `carrier < approved`, 166 `carrier < purchase`, and 23 `delivered < carrier`.
6. **Referential integrity checks** — Executed `scripts/10_referential_integrity_deep.py`; broke down 775 itemless orders (`603` unavailable, `164` canceled, `5` created, `2` invoiced, `1` shipped; `0` delivered), identified 1 paymentless delivered order (`bfbd0f9bdef84302105ad712db648a6c`), and reconciled item+freight (`15,843,409.78`) vs. payments (`15,846,280.17`) across 98,665 orders (`98,405` within R$0.05).
7. **Investigate cancelled and unavailable orders** — Executed `scripts/11_investigate_order_statuses.py`; quantified `delivered` (`96,478` orders, `4.16` avg review) vs. `canceled` (`625` orders, `1.80` avg review) and `unavailable` (`609` orders, `1.53` avg review); decided to retain all orders with an `is_delivered` flag for realized GMV.
8. **Apply justified cleaning methods** — Updated `.gitignore` (`data_cleaned/`), built and executed `scripts/12_clean_datasets.py`; generated all 9 cleaned CSVs in `data_cleaned/` (`geolocation` deduplicated & aggregated from `1,000,163` to `19,010` unique Brazil-bounded zip rows; `74` category translations).
9. **Document transformations** — Created `docs/05_data_quality_and_cleaning_log.md` with full Data Quality Report, Cleaning Decision Log, and raw-vs-cleaned row reconciliation.
10. **Validate cleaned datasets** — Executed `scripts/13_validate_cleaned_data.py`; all assertions passed across all 9 cleaned tables.

### Pending Tasks
- *(None — Phase 3 complete)*

---

## Phase 4: Database Design & SQL Implementation — [IN PROGRESS]

### Completed Tasks
- *(None yet)*

### Pending Tasks
1. Create PostgreSQL database *(Current)*
2. Design tables
3. Define keys and constraints
4. Load cleaned datasets
5. Validate row counts
6. Write SQL joins
7. Implement CTEs
8. Implement window functions
9. Create analytical views
10. Validate query results

---

## Upcoming Phases (Locked Until Explicit Approval)
- [ ] Phase 5: Exploratory Data Analysis
- [ ] Phase 6: Advanced Business & Customer Analytics
- [ ] Phase 7: Analytical Data Architecture & KPI Development
- [ ] Phase 8: Interactive Dashboard Development Using Plotly & Dash
- [ ] Phase 9: Application Testing, Deployment & Business Insights
- [ ] Phase 10: GitHub Documentation & Resume Preparation

---

## Files Created
- `PROJECT_PROGRESS.md` — Project progress and milestone tracker.
- `.gitignore` — Excludes `dataset/`, virtual environments, `.env` secrets, and temporary artifacts from GitHub.
- `README.md` — Project overview, technology stack, 10-phase roadmap, and repository structure.
- `scripts/01_inspect_dimensions.py` — Read-only script to inspect row counts, column counts, and column names of all 9 CSV files.
- `scripts/02_inspect_dtypes.py` — Read-only script to inspect inferred Pandas data types and null counts/percentages across all 9 CSV files.
- `scripts/03_check_keys.py` — Read-only script to verify primary and composite key uniqueness across all 9 CSV files.
- `scripts/04_check_relationships.py` — Read-only script to verify foreign-key referential coverage and detect orphan keys across all 9 CSV files.
- `docs/02_erd_and_relationships.md` — Mermaid ERD and empirically verified relationship/join matrix for all 9 tables.
- `docs/03_data_dictionary.md` — Comprehensive 52-column Data Dictionary across all 9 datasets.
- `docs/04_table_grain_and_inventory.md` — Consolidated data inventory, table grain, metric-to-grain mapping, and anti-duplication join rules.
- `scripts/05_missing_value_analysis.py` — Diagnostic script breaking down order nulls by status, product null revenue impact, and whitespace-only strings.
- `scripts/06_duplicate_detection.py` — Diagnostic script checking exact full-row duplicates, geolocation multiplicity, and city/state consistency.
- `scripts/07_validate_dtypes.py` — Diagnostic script validating timestamp parseability, nullable integer integrity, and zip-prefix bounds.
- `scripts/08_outlier_investigation.py` — Diagnostic script profiling numeric quantiles, zero/negative anomalies, and out-of-Brazil geolocation coordinates.
- `scripts/09_date_validation.py` — Diagnostic script verifying historical date bounds and chronological order/review timestamp sequences.
- `scripts/10_referential_integrity_deep.py` — Diagnostic script auditing itemless/paymentless orders and reconciling `price + freight_value` against `payment_value`.
- `scripts/11_investigate_order_statuses.py` — Diagnostic script summarizing order counts, revenue, payments, and review scores by `order_status`.
- `scripts/12_clean_datasets.py` — Modular cleaning pipeline producing 9 cleaned CSVs in `data_cleaned/`.
- `docs/05_data_quality_and_cleaning_log.md` — Formal Data Quality Report, Cleaning Decision Log, and row-count reconciliation.
- `scripts/13_validate_cleaned_data.py` — Automated assertion suite validating all 9 cleaned CSVs in `data_cleaned/`.

## Technical Decisions
- Technology stack locked to Python, Pandas, NumPy, PostgreSQL, Plotly, and Dash (no Power BI / DAX).
- Historical dataset scope: Brazilian E-Commerce Public Dataset by Olist (primarily 2016–2018), stored in `dataset/` and excluded from Git.
- Python runtime: `E:\python\python.exe` (Anaconda environment with `pandas` installed).

## Known Issues
- None at this stage.
