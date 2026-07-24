# Power BI Dashboard Specification & Visual Layout Guide

## Executive Dashboard Layout Architecture

The Power BI solution consists of **5 interactive executive report pages** designed for C-suite biopharmaceutical leadership:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       POWER BI DASHBOARD PAGE SUITE                         │
├─────────────────────────────────────────────────────────────────────────────┤
│  Page 1: Executive Market Overview & Financial Sizing (TAM / SAM / SOM)     │
│  Page 2: Epidemiology, Patient Flow & Biomarker Subsegmentation             │
│  Page 3: Competitor Landscape, Market Share & Pricing Matrix               │
│  Page 4: Regional Infrastructure, Hospital Tiers & Market Access            │
│  Page 5: 5-Year Commercial Launch Forecast & Sensitivity Analysis          │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Page-by-Page Visual Specification

### Page 1: Executive Market Overview (TAM / SAM / SOM)
- **Top Card KPI Banner**:
  - TAM 2024 (INR 2,555 Cr / USD 30.6M)
  - SAM 2024 (INR 849 Cr / USD 10.2M)
  - SOM 2030 Peak Forecast (INR 569 Cr / USD 6.8M)
  - SOM 5-Yr CAGR (27.6%)
- **Visual 1 (Funnel Visual)**: Patient Sizing Funnel from Incident Cases (73,000) -> Diagnosed (38,690) -> Advanced Stage III/IV (29,600) -> SAM Fit (24,270) -> SOM Target (11,160).
- **Visual 2 (Combo Area/Line Chart)**: 2024–2030 Revenue Sizing Trajectory (TAM vs SAM vs SOM Forecast).
- **Slicers**: Year, Region, Payer Type.

---

### Page 2: Epidemiology & Biomarker Subsegmentation
- **Visual 1 (Choropleth Map / State Bar Chart)**: Age-Standardized Incidence Rate (ASR) per 100k by Indian State (High burden in Mizoram, Sikkim, Assam, Tamil Nadu).
- **Visual 2 (Trebond / Matrix Grid)**: Biomarker Cohort Overlap (CLDN18.2 High vs HER2+ vs PD-L1 CPS >= 5).
- **Visual 3 (Bar Chart)**: Mean Diagnostic Delay by Disease Stage at Presentation.

---

### Page 3: Competitor Landscape & Pricing Matrix
- **Visual 1 (Donut Chart)**: 2024 Brand Revenue Market Share % (Keytruda, Opdivo, Cyramza, Herceptin, XELOX).
- **Visual 2 (Scatter Plot / Bubble Chart)**: Price per Cycle (INR) vs Annual Patient Volume (Bubble size = Total Brand Revenue).
- **Visual 3 (Table Visual)**: Competitor Pricing Matrix & Cost Premium Ratio vs Standard Chemotherapy.

---

### Page 4: Regional Infrastructure & Market Access
- **Visual 1 (Stacked Column Chart)**: Hospital Accounts by Region & Tier (Tier 1 Metro vs Tier 2 Regional vs Tier 3 Distal).
- **Visual 2 (Gauge Visual)**: Diagnostic IHC Lab Availability % in Tier 1/2 Hospitals (82.5% Target).
- **Visual 3 (Clustered Bar Chart)**: PM-JAY & CGHS Government Scheme Empanellment by Hospital Tier.

---

### Page 5: Launch Strategy & Sensitivity Forecast
- **Visual 1 (Waterfalls Visual)**: Revenue Drivers from Base Biomarker Pool to Net Revenue Capture.
- **Visual 2 (Heatmap Grid)**: Multi-Variable Sensitivity Matrix (Diagnostic Access Rate vs Pricing Tier Modifier).
