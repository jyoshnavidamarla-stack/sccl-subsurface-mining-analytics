import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")  # Saves high-res PNGs cleanly without blocking pop-ups
import matplotlib.pyplot as plt
import seaborn as sns

# Set clean, publication-ready visual styling
sns.set_theme(style="whitegrid", context="talk")
plt.rcParams["figure.dpi"] = 300

# ==============================================================================
# 1. LOAD ALL 5 EXPORTED MYSQL CSV DATASETS
# ==============================================================================
df_qc = pd.read_csv("query1_drilling_core_recovery_audit_results.csv")
df_geotech = pd.read_csv("query2_geotech_rqd_profile.csv")
df_coal = pd.read_csv("query3_coal_quality_grades.csv")
df_blocks = pd.read_csv("query4_block_kpi_summary.csv")
df_cum_rec = pd.read_csv("query5_cumulative_borehole_recovery.csv")

print("--- Dataset Shapes (All 5 Queries) ---")
print(f"1. Drilling QC Audit:            {df_qc.shape}")
print(f"2. Geotech RQD Profile:          {df_geotech.shape}")
print(f"3. Coal Quality Assays:          {df_coal.shape}")
print(f"4. Block KPI Summary:            {df_blocks.shape}")
print(f"5. Cumulative Borehole Recovery: {df_cum_rec.shape}\n")

# ==============================================================================
# 2. STATISTICAL CORRELATION ANALYSIS (COAL QUALITY & GEOTECHNICAL)
# ==============================================================================
print("--- Coal Quality Summary Statistics ---")
print(df_coal[["ash_pct", "moisture_pct", "gcv_kcal_kg"]].describe().round(2), "\n")

corr_ash_gcv = df_coal["ash_pct"].corr(df_coal["gcv_kcal_kg"])
corr_moist_gcv = df_coal["moisture_pct"].corr(df_coal["gcv_kcal_kg"])
print(f"Pearson Correlation (Ash % vs GCV):      {corr_ash_gcv:.3f}")
print(f"Pearson Correlation (Moisture % vs GCV): {corr_moist_gcv:.3f}\n")

# ==============================================================================
# CHART 1 (Query 3): ASH % VS. GROSS CALORIFIC VALUE (GCV) REGRESSION
# ==============================================================================
plt.figure(figsize=(10, 6))
sns.regplot(
    data=df_coal,
    x="ash_pct",
    y="gcv_kcal_kg",
    scatter=False,
    color="crimson",
    line_kws={"label": f"Linear Trend (r = {corr_ash_gcv:.3f})"},
)
sns.scatterplot(
    data=df_coal,
    x="ash_pct",
    y="gcv_kcal_kg",
    hue="seam_name",
    style="verified_gcv_grade",
    s=130,
    palette="viridis",
)
plt.title(
    "Impact of Ash Content (%) on Gross Calorific Value (GCV)",
    fontweight="bold",
)
plt.xlabel("Ash Content (%)")
plt.ylabel("Gross Calorific Value (kcal/kg)")
plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=10)
plt.tight_layout()
plt.savefig("07_py_ash_vs_gcv_regression.png", bbox_inches="tight")
plt.close()

# ==============================================================================
# CHART 2 (Query 2): GEOTECHNICAL RQD % BY LITHOLOGY
# ==============================================================================
plt.figure(figsize=(10, 6))
sns.barplot(
    data=df_geotech,
    x="lithology",
    y="rqd",
    hue="deere_rqd_class",
    dodge=False,
    palette="RdYlGn",
)
plt.axhline(
    50,
    color="red",
    linestyle="--",
    linewidth=1.5,
    label="50% RQD Roof-Support Threshold",
)
plt.title(
    "Rock Quality Designation (RQD %) Across Subsurface Lithologies",
    fontweight="bold",
)
plt.xlabel("Lithology / Strata Type")
plt.ylabel("RQD (%)")
plt.xticks(rotation=20, ha="right")
plt.legend(loc="lower right", fontsize=10)
plt.tight_layout()
plt.savefig("08_py_geotech_rqd_by_lithology.png", bbox_inches="tight")
plt.close()

# ==============================================================================
# CHART 3 (Query 4): BLOCK-LEVEL EXTRACTABLE RESERVES VS. AVERAGE GCV
# ==============================================================================
fig, ax1 = plt.subplots(figsize=(10, 6))

sns.barplot(
    data=df_blocks,
    x="block_name",
    y="extractable_reserves_mt",
    color="steelblue",
    alpha=0.85,
    ax=ax1,
)
ax1.set_ylabel(
    "Extractable Reserves (Million Tonnes)",
    color="steelblue",
    fontweight="bold",
)
ax1.set_xlabel("Mining Block (Godavari Valley Coalfield)")
ax1.tick_params(axis="x", rotation=20)

ax2 = ax1.twinx()
sns.lineplot(
    data=df_blocks,
    x="block_name",
    y="avg_gcv_kcal_kg",
    color="darkorange",
    marker="o",
    linewidth=2.5,
    markersize=9,
    ax=ax2,
)
ax2.set_ylabel("Average GCV (kcal/kg)", color="darkorange", fontweight="bold")
ax2.grid(False)

plt.title(
    "Mining Block Extractable Reserves (MT) vs. Coal Thermal Quality (GCV)",
    fontweight="bold",
)
plt.tight_layout()
plt.savefig("09_py_block_reserves_vs_gcv.png", bbox_inches="tight")
plt.close()

# ==============================================================================
# CHART 4 (Query 5): DEPTH-WISE CUMULATIVE BOREHOLE CORE RECOVERY
# ==============================================================================
plt.figure(figsize=(10, 6))
sns.lineplot(
    data=df_cum_rec,
    x="from_depth_m",
    y="running_recovery_pct",
    hue="borehole_id",
    marker="o",
    linewidth=2.2,
)
plt.axhline(
    85,
    color="green",
    linestyle="--",
    linewidth=1.3,
    label="85% Coal Recovery Standard",
)
plt.title(
    "Depth-Wise Running Core Recovery Progression by Borehole",
    fontweight="bold",
)
plt.xlabel("Drilling Depth (meters)")
plt.ylabel("Running Core Recovery (%)")
plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=10)
plt.tight_layout()
plt.savefig("10_py_cumulative_borehole_recovery.png", bbox_inches="tight")
plt.close()

print(
    "SUCCESS: All 4 high-resolution charts (07_ through 10_) saved to folder!"
)