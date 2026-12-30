# Soil Data Logger — 10-Year Polygon Monitoring & Intelligence Platform

A continuous soil data logging, comparison, and analytics platform that records, monitors, and compares soil metrics across defined geographic polygons from the day of initiation for up to **10 years**. Every approved project receives a **dedicated dashboard** to tally, visualize, track historical changes, and maintain auditable long-term soil records.

---

## 1. Project Direction & Roadmap

1. **Phase 1 — Ingestion & Polygon Setup**
   - Define project boundaries using GeoJSON polygons (EPSG:4326).
   - Register baseline ("Day 0") soil sample records and map sensor nodes / manual lab tests to each polygon.
   - Standardize incoming payloads (CSV, JSON, MQTT/HTTP telemetry).

2. **Phase 2 — Continuous Logging & Validation (Years 0–10)**
   - Automated daily/hourly ingestion from field sensors and periodic lab-verified entries.
   - Time-series storage with immutable audit logs (append-only raw table + versioned corrected table).
   - Quality control: range checks, missing-data flags, drift detection, and outlier tagging.

3. **Phase 3 — Comparison Engine & Dedicated Dashboards**
   - Per-project dashboard showing live status, Day 0 vs. Current vs. Year-over-Year deltas, and cumulative tallies.
   - Cross-polygon benchmarking (control vs. intervention plots).
   - Exportable audit reports (CSV, PDF, GeoJSON).

4. **Phase 4 — Machine Learning & Satellite Fusion**
   - Combine ground telemetry with multispectral satellite imagery (e.g., Sentinel-2 NDVI, NDMI, BSI).
   - Train forecasting and anomaly-detection models as historical data accumulates.

---

## 2. Core Soil Calculations & Formulas

All calculations are performed server-side (and mirrored in SQL/Python analytics pipelines) against each polygon's **Day 0 Baseline**.

### A. Soil Organic Carbon (SOC) Stock
$$\text{SOC Stock (t C/ha)} = \text{SOC (\%)} \times \text{BD (g/cm}^3\text{)} \times \text{Depth (cm)} \times \left(1 - \frac{\text{CF (\%)}}{100}\right)$$
- **BD**: Bulk Density ($\text{g/cm}^3$)
- **CF**: Coarse Fragments ($>2\text{ mm}$, %)
- **$\text{CO}_2\text{e}$ Equivalent:** $\text{CO}_2\text{e (t/ha)} = \text{SOC Stock} \times 3.67$

### B. Baseline Change & Percentage Delta
$$\Delta_t = V_t - V_0$$
$$\%\Delta_t = \left(\frac{V_t - V_0}{V_0}\right) \times 100$$
- Applies to pH, EC, N, P, K, SOC, Bulk Density, and Soil Moisture.

### C. Time-Series Trend & Annual Rate of Change
- Linear slope over $N$ days using ordinary least squares (OLS):
  $$m = \frac{\sum (t_i - \bar{t})(V_i - \bar{V})}{\sum (t_i - \bar{t})^2}$$
- **Annualized Rate:** $\text{Rate/year} = m \times 365.25$

### D. Nutrient Balance (NPK Tally)
$$\text{Net Balance} = \text{Inputs (Fertilizer/Biochar/Compost)} - \text{Outputs (Crop Uptake + Leaching/Loss)}$$

### E. Moving Average & Smoothing
$$\text{SMA}_k(t) = \frac{1}{k}\sum_{i=0}^{k-1} V_{t-i}$$
Used for 7-day, 30-day, and seasonal (90-day) dashboard trend lines.

### F. Sensor Drift & Calibration Offset
$$V_{\text{calibrated}} = a \cdot V_{\text{raw}} + b$$
Recalculated whenever periodic lab tests are logged against sensor nodes.

---

## 3. Recommended Tech Stack (All Languages)

| Layer | Language / Technology | Purpose |
| :--- | :--- | :--- |
| **Firmware / Edge** | C / C++ (Arduino / ESP-IDF) or MicroPython | Soil sensor reading, local buffering, Wi-Fi/LoRa transmission |
| **Backend & API** | Python (FastAPI) or Node.js (TypeScript) | Data ingestion, validation, project RBAC, REST/WebSocket APIs |
| **Database** | PostgreSQL + PostGIS + TimescaleDB (SQL) | Polygon spatial queries + 10-year time-series hypertables |
| **Data Processing** | Python (`pandas`, `numpy`, `geopandas`, `shapely`) | Cleaning, aggregation, spatial joins, soil calculations |
| **Dashboards / UI** | TypeScript (React / Next.js) or Power BI / Grafana | Dedicated per-project dashboard, maps, and historical tallies |
| **Automation / CI** | YAML (GitHub Actions), Bash | Scheduled ETL runs, backups, automated QC checks |
| **Documentation** | Markdown, JSON Schema, GeoJSON | Specs, API contracts, and polygon definitions |

---

## 4. Machine Learning Pipeline

1. **Data Preprocessing**
   - Resample irregular timestamps to uniform daily/weekly buckets.
   - Impute short sensor gaps (linear/spline interpolation); flag long gaps rather than fabricating data.
   - Extract spatial features (polygon area, elevation, slope, soil texture class) and temporal features (day of year, cumulative rainfall, days since initiation).

2. **Anomaly & Fault Detection**
   - **Isolation Forest / Z-score / IQR** to catch sudden sensor spikes, frozen readings, or battery-drop artifacts.

3. **Forecasting (1–10 Year Horizon)**
   - **Baseline:** Prophet / SARIMAX for seasonal moisture, temperature, and EC trends.
   - **Tabular / Multi-feature:** LightGBM / XGBoost / Random Forest predicting SOC, NPK, and moisture trajectories using weather + management inputs.
   - **Deep Learning (when data volume scales):** LSTM / Temporal Fusion Transformer for multi-polygon multivariate forecasting.

4. **Model Evaluation Metrics**
   - Regression: RMSE, MAE, $R^2$
   - Anomaly detection: Precision, Recall, F1-score
   - Always validate with **time-based splits** (never random k-fold on time-series).

---

## 5. Recommended Repository Structure

```text
data-logger-soil-/
├── README.md
├── docs/                 # Architecture, SOPs, calculation specs
├── schemas/              # JSON Schema for telemetry & GeoJSON polygons
├── database/             # PostGIS + TimescaleDB SQL migrations
├── firmware/             # C++/MicroPython edge logger code
├── ingestion/            # Python/Node API & MQTT collectors
├── analytics/            # Python calculation & QC pipelines
├── ml/                   # Training, evaluation, and inference scripts
├── dashboard/            # Frontend or BI templates per project
└── .github/workflows/    # Automated CI/CD and QC checks
```

---

## 6. Getting Started

```bash
git clone https://github.com/soumodip18/data-logger-soil-.git
cd data-logger-soil-
```

1. Add your project polygon definition in `schemas/`.
2. Configure database migrations in `database/`.
3. Run the ingestion and calculation pipeline on Day 0 baseline records to initialize your project dashboard.
