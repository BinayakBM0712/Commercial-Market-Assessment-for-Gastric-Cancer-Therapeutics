# Power BI Data Model Architecture & DAX Specification

## 1. Data Model Overview (Star-Schema)
The Power BI commercial dashboard is designed around an enterprise **Star-Schema** data model optimized for fast DAX query performance, drill-through capabilities, and dynamic cross-filtering.

```
                    ┌─────────────────────────┐
                    │     dim_demographics    │
                    └────────────┬────────────┘
                                 │ 1:N (Patient_ID)
                                 ▼
┌──────────────────┐    ┌─────────────────────────┐    ┌──────────────────┐
│  dim_therapies   ├───►│   fact_patient_cohorts  │◄───┤  dim_hospitals   │
└────────┬─────────┘1:N └─────────────────────────┘1:N └──────────────────┘
         │ (Assigned_Therapy)               (Region)
         │ 1:N (Brand_Name)
         ▼
┌──────────────────────────┐             ┌──────────────────────────────────┐
│   fact_competitor_sales  │             │ fact_market_sizing_projections   │
└──────────────────────────┘             └──────────────────────────────────┘
```

## 2. Table Relationships & Cardinalities
1. **`dim_demographics` [1] ─── [N] `fact_patient_cohorts`**
   - Key: `Patient_ID` -> `Patient_ID`
   - Cross-filtering: Single (Demographics filters Patient Cohorts)
2. **`dim_therapies` [1] ─── [N] `fact_patient_cohorts`**
   - Key: `Brand_Name` -> `Assigned_Therapy`
   - Cross-filtering: Single
3. **`dim_therapies` [1] ─── [N] `fact_competitor_sales`**
   - Key: `Brand_Name` -> `Brand_Name`
   - Cross-filtering: Single
4. **`dim_hospitals` [1] ─── [N] `fact_patient_cohorts`**
   - Key: `Region` -> `Region`
   - Cross-filtering: Both / Bi-directional for geographic drill-down.

---

## 3. Core DAX Measure Definitions

### A. Market Sizing & Financial Metrics
- **TAM 2024 (INR Crores)**:
  `[Total Addressable Market (TAM) INR Cr] = SUM('fact_market_sizing_projections'[TAM_INR_Crores])`
- **SAM 2024 (INR Crores)**:
  `[Serviceable Available Market (SAM) INR Cr] = SUM('fact_market_sizing_projections'[SAM_INR_Crores])`
- **SOM 2030 Peak Forecast (INR Crores)**:
  `[Serviceable Obtainable Market (SOM) Revenue INR Cr] = SUM('fact_market_sizing_projections'[SOM_Revenue_INR_Crores])`
- **SOM Penetration Rate (%)**:
  `[SOM Penetration Rate %] = DIVIDE([Serviceable Obtainable Market (SOM) Revenue INR Cr], [Serviceable Available Market (SAM) INR Cr], 0) * 100`

### B. Competitive Performance Metrics
- **Total Market Revenue (INR Crores)**:
  `[Total Competitor Market Revenue INR Cr] = CALCULATE(SUM('fact_competitor_sales'[Annual_Revenue_INR_Crores]), 'fact_competitor_sales'[Brand_Name] <> "NovaGast-CLDN (Our Asset)")`
- **Brand Revenue Share (%)**:
  `[Brand Revenue Market Share %] = DIVIDE(SUM('fact_competitor_sales'[Annual_Revenue_INR_Crores]), [Total Competitor Market Revenue INR Cr], 0) * 100`

---

## 4. Color Palette & Aesthetic Guidelines
- **Primary Header & Dark Mode Background**: `#0F172A` (Slate Navy)
- **Accent Primary (Our Asset)**: `#0EA5E9` (Vibrant Cyan / Teal)
- **Competitor Immunotherapy**: `#8B5CF6` (Royal Purple)
- **Standard Chemotherapy Benchmark**: `#64748B` (Neutral Gray)
- **Card KPI Highlight**: `#10B981` (Emerald Green)
