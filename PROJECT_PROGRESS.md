# Project Progress Tracker — Retail Business Intelligence & Sales Analytics Platform

**Last Updated:** 2026-11-27  
**Current Phase:** Phase 2 — Data Acquisition & Understanding  
**Current Task:** Task 6 Complete (Relationships & Referential Coverage Verified) → Moving to Task 7 (Build Entity Relationship Diagram)  
**Validation Status:** Phase 2 Tasks 1–6 Validated  
**Next Approved Task:** Phase 2, Task 7 — Build Entity Relationship Diagram (ERD)

---

## Phase 1: Business Understanding & Problem Definition — [CLOSED / APPROVED TO PROCEED]
- High-level business scenario, stakeholders, business objectives, and scope aligned.
- User explicitly authorized moving to Phase 2 and creating `README.md`.

---

## Phase 2: Data Acquisition & Understanding — [IN PROGRESS]

### Completed Tasks
1. **Verify/Download all dataset files** — Confirmed all 9 Olist CSV files are present in `dataset/`.
2. **Organize raw data** — Raw data isolated in `dataset/` and excluded from GitHub via `.gitignore`.
3. **Inspect dimensions and columns** — Executed `scripts/01_inspect_dimensions.py` across all 9 CSVs; verified exact row/column counts and column names.
4. **Examine data types** — Executed `scripts/02_inspect_dtypes.py` across all 9 CSVs; documented inferred Pandas `dtypes`, null counts, and null percentages.
5. **Identify keys (primary & foreign)** — Executed `scripts/03_check_keys.py`; verified single/composite PKs across all 9 tables (discovered `review_id` is not unique alone, `['review_id', 'order_id']` is unique; `geolocation` has 19,015 unique zip prefixes across 1,000,163 rows; 96,096 unique customers across 99,441 orders).
6. **Investigate relationships** — Executed `scripts/04_check_relationships.py`; verified 0 orphans on all core transactional FKs, discovered 2 unmapped categories (`pc_gamer`, `portateis_cozinha_e_preparadores_de_alimentos`), 157 customer zip orphans, and 7 seller zip orphans.

### Pending Tasks
7. Build Entity Relationship Diagram (ERD) *(Next)*
5. Identify keys (primary & foreign)
6. Investigate relationships
7. Build Entity Relationship Diagram (ERD)
8. Create data dictionary
9. Document table grain

---

## Upcoming Phases (Locked Until Explicit Approval)
- [ ] Phase 3: Data Quality Assessment & Cleaning
- [ ] Phase 4: Database Design & SQL Implementation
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

## Technical Decisions
- Technology stack locked to Python, Pandas, NumPy, PostgreSQL, Plotly, and Dash (no Power BI / DAX).
- Historical dataset scope: Brazilian E-Commerce Public Dataset by Olist (primarily 2016–2018), stored in `dataset/` and excluded from Git.
- Python runtime: `E:\python\python.exe` (Anaconda environment with `pandas` installed).

## Known Issues
- None at this stage.
