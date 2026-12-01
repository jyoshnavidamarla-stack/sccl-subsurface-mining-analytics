# SCCL-Coal-Exploration-analytics
Surface and Subsurface geotechnical risk screening and coal assay database pipeline using MySQL, Python, and Excel.

## Phase 1: MySQL Database & Analytical Results

### 1. Database Table Row Counts
![Database Row Counts](01_row_counts.png)

### 2. Drilling Core Recovery QC Audit (>=85% Coal / >=70% Non-Coal)
![Core Recovery QC](02_core_recovery_qc.png)

### 3. Geotechnical Roof & Strata Stability (RQD Profile)
![Geotechnical RQD Profile](03_geotech_rqd_profile.png)

### 4. Coal Quality & GCV Grade Verification (G1–G17)
![Coal Quality Grades](04_coal_quality_grades.png)

### 5. Block-Level Reserve Recoverability & Geotechnical KPIs
![Block KPI Summary](05_block_kpi_summary.png)

### 6. Cumulative Borehole Core Recovery & Depth Progression
![Cumulative Borehole Recovery](06_cumulative_borehole_recovery.png)


---

## Phase 2: Python Exploratory Data Analysis & Statistical Visualizations

Performed statistical correlation analysis and automated 300-DPI visualization generation (`pandas`, `numpy`, `matplotlib`, `seaborn`) using the analytical outputs exported from MySQL (`03_sccl_eda_visualization.py`).

### Key Statistical Findings
* **Ash Content vs. Gross Calorific Value (GCV):** Strong negative Pearson correlation (r = -0.992), quantifying thermal energy degradation as mineral ash increases across seams.
* **Moisture Content vs. GCV:** Strong negative Pearson correlation (r = -0.995).

### 7. Ash Content (%) vs. Gross Calorific Value (GCV) Regression
![Ash vs GCV Regression](07_py_ash_vs_gcv_regression.png)

### 8. Geotechnical Rock Quality Designation (RQD %) by Lithology
![Geotech RQD by Lithology](08_py_geotech_rqd_by_lithology.png)

### 9. Mining Block Extractable Reserves (MT) vs. Average Coal Quality (GCV)
![Block Reserves vs GCV](09_py_block_reserves_vs_gcv.png)

### 10. Depth-Wise Running Core Recovery Progression by Borehole
![Cumulative Borehole Recovery Python](10_py_cumulative_borehole_recovery.png)



