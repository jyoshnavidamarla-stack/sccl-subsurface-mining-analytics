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

---

## Phase 3: Executive BI Dashboard & Business Storytelling (Excel)

![SCCL Subsurface Mining & Coal Quality Executive Dashboard](04_sccl_executive_dashboard.png)

### Key Analytical Findings
* **Extractable Coal Reserves (`438.2 MT` Total):** Evaluated reserve distribution across four Godavari Valley Coalfield blocks, identifying **Manuguru PKOC-IV Mine (`165.4 MT`)** as the primary production hub, followed by Kothagudem Exploration Block 01 (`112.5 MT`), Padmavathi Khani Incline (`98.2 MT`), and Yellandu King Seam Sector (`62.1 MT`).[cite: 7]
* **Thermal Coal Quality (`4,199 kcal/kg` Average GCV):** Benchmarked Gross Calorific Value across nine coal seams, highlighting high-grade thermal coal in **King Seam (Main) (`5,920 kcal/kg`)** and **King Seam (Bottom) (`5,650 kcal/kg`)** versus lower-calorific upper/shaly horizons like TST Seam (`2,320 kcal/kg`).[cite: 7]
* **Geotechnical Roof & Slope Risk (`16` Logged Zones):** Classified borehole strata using **Deere's Rock Quality Designation (RQD)** standards, revealing that **9 of 15 categorized intervals** fall into **Poor (`25–50%`)** or **Very Poor (`0–25%`)** rock-mass classes—flagging zones requiring reinforced roof bolting and bench-slope stabilization.[cite: 7]
* **Drilling Core Recovery QC (`75%` Pass Rate):** Audited 16 core runs against industry recovery thresholds (`≥85%` for coal seams, `≥70%` for non-coal strata), confirming **12 compliant runs** (`9` non-coal, `3` coal) while isolating **4 Core Loss Alerts** for geological re-logging.[cite: 7]

### Dashboard Architecture (`04_sccl_executive_dashboard.xlsx`)
* **`Executive_Dashboard`:** A gridline-free, 2×2 executive summary featuring four top-line KPI cards and four synchronized PivotCharts styled in a monochromatic corporate palette.[cite: 5, 7]
* **Analytical & Modeling Tabs:** Backed by structured data tabs (`1_Drilling_QC`, `2_Geotech_RQD`, `3_Coal_Quality`, `4_Block_KPIs`, `5_Cumulative_Reserves`) and a hidden `Helper_Tables` PivotTable layer for automated metric aggregation.[cite: 5, 6]


