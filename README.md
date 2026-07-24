# Commercial Market Assessment for Gastric Cancer Therapeutics (India Market)

[![IQVIA Analytics](https://img.shields.io/badge/IQVIA-Commercial_Analytics-blue.svg)](https://www.iqvia.com/)
[![Python 3.14+](https://img.shields.io/badge/Python-3.14%2B-brightgreen.svg)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/Database-SQLite_3-blue.svg)](https://www.sqlite.org/)
[![Power BI](https://img.shields.io/badge/Power_BI-Dashboard_Suite-yellow.svg)](https://powerbi.microsoft.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An **industry-grade, production-quality healthcare analytics repository** modeling the commercial viability, epidemiological disease burden, competitor dynamics, patient subsegmentation, and 5-year revenue forecast for launching a novel targeted gastric cancer therapeutic in India.

---

## Executive Summary & Key Metrics

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                              EXECUTIVE METRICS DASHBOARD                                │
├───────────────────────────────┬───────────────────────────────┬─────────────────────────┤
│  TAM 2024 (Baseline)          │  SAM 2024 (1L Systemic Fit)   │  SOM 2030 (Peak Revenue)│
│  ₹2,555.0 Cr ($30.6M USD)     │  ₹849.4 Cr ($10.2M USD)       │  ₹569.5 Cr ($6.8M USD)  │
├───────────────────────────────┼───────────────────────────────┼─────────────────────────┤
│  Annual Incident Cases (2024) │  High ASR Regional Hotspot    │  Targetable Biomarker   │
│  73,000 Cases (2.8% CAGR)     │  Mizoram (48.2 ASR per 100k)  │  46.0% (CLDN18.2 High/Mod)│
└───────────────────────────────┴───────────────────────────────┴─────────────────────────┘
```

---

## 1. Project Overview & Business Scenario
A global biopharmaceutical company is planning to introduce a novel targeted therapeutic asset (**NovaGast-CLDN**, a CLDN18.2 / targeted combination regimen) into the Indian oncology market. 

Gastric cancer is a major cause of cancer-related mortality in India, characterized by high disease incidence in specific geographic clusters (Northeast and South India) and late-stage presentation. Management required a comprehensive commercial market assessment to evaluate:
1. **Total Addressable Market (TAM)**, **Serviceable Available Market (SAM)**, and **Serviceable Obtainable Market (SOM)** valuation.
2. **Epidemiological baseline & regional distribution** across Indian states.
3. **Competitor positioning & pricing dynamics** (Standard-of-care Chemotherapy, Biosimilar Trastuzumab, Checkpoint Inhibitors Pembrolizumab & Nivolumab).
4. **Patient subsegmentation by biomarker expression** (CLDN18.2, HER2+, PD-L1 CPS).
5. **Hospital account prioritization & market access strategies** across Tier 1 Comprehensive Cancer Centers and Tier 2 regional oncology hubs.

---

## 2. Business Objectives
- Build a relational Star-Schema analytics database (`gastric_cancer_commercial.db`) using grounded public epidemiology data (GLOBOCAN 2022/2024, ICMR-NCDIR) and synthetic commercial data.
- Develop dynamic Python & SQL data pipelines to calculate market sizing cascades, 5-year CAGR trajectories, and multi-variable sensitivity models.
- Deliver an executive C-suite Power BI dashboard specification and DAX measure suite.
- Formulate actionable, consulting-grade strategic launch recommendations (4-P Execution Framework).

---

## 3. Tech Stack
- **Programming & Data Pipeline**: Python 3.14+, Pandas, NumPy, SciPy
- **Database Engine**: SQLite 3, ANSI SQL, DDL Schemas, Analytical Views
- **Data Visualization**: Matplotlib, Seaborn, Power BI Desktop
- **Export & Documentation**: OpenPyXL, Jupyter Notebooks, Markdown Report Suite

---

## 4. Repository Structure

```
Commercial-Market-Assessment-Gastric-Cancer/
├── README.md                                    # Executive repository documentation
├── requirements.txt                              # Python environment dependencies
├── LICENSE                                       # MIT License
├── .gitignore                                    # File exclusion rules
├── data/
│   ├── raw/                                      # Grounded epidemiology & raw data CSVs
│   │   ├── globocan_india_gastric_cancer_2022_2024.csv
│   │   ├── icmr_ncdir_regional_registry_data.csv
│   │   ├── india_healthcare_infrastructure_raw.csv
│   │   └── gastric_cancer_therapeutics_market_raw.csv
│   └── processed/                                # Cleaned Star-Schema CSVs & SQLite DB
│       ├── dim_demographics.csv
│       ├── dim_therapies.csv
│       ├── dim_hospitals.csv
│       ├── fact_epidemiology_regional.csv
│       ├── fact_patient_cohorts.csv
│       ├── fact_competitor_sales.csv
│       ├── fact_market_sizing_projections.csv
│       └── gastric_cancer_commercial.db
├── src/                                          # Modular Python ETL & Analytical Engines
│   ├── __init__.py
│   ├── data_generator.py                         # Ingestion & raw data generation
│   ├── etl_pipeline.py                           # Cleaning, transformation & SQLite loading
│   ├── market_sizing_engine.py                   # TAM/SAM/SOM calculation & sensitivity
│   ├── competitor_analysis.py                    # Market share, HHI & pricing matrix
│   └── regional_patient_segmentation.py          # Regional clustering & biomarker splits
├── sql/                                          # SQL DDL Schemas, Views & Analytical Queries
│   ├── 01_create_schema.sql                      # Star-Schema DDL definitions
│   ├── 02_create_views.sql                       # Analytical database views
│   └── 03_kpi_analytical_queries.sql             # 15 C-Suite business KPI queries
├── notebooks/                                    # Interactive Analytical Workflow Notebooks
│   ├── 01_data_etl_and_database_setup.ipynb
│   ├── 02_exploratory_data_analysis.ipynb
│   ├── 03_market_sizing_tam_sam_som.ipynb
│   ├── 04_competitor_landscape_and_pricing.ipynb
│   └── 05_patient_segmentation_and_regional_clusters.ipynb
├── dashboard/                                    # Power BI Architecture & DAX Code
│   ├── PowerBI_Data_Model_and_DAX.md             # Data model & measure specification
│   ├── PowerBI_Dashboard_Specification.md        # Page visual layout guide
│   └── dax_measures.dax                          # 25+ production DAX measures
├── reports/                                      # C-Suite Deliverables & Strategy Briefs
│   ├── Executive_Summary_IQVIA.md                # C-suite executive briefing document
│   ├── Strategic_Business_Recommendations.md     # Commercial launch strategy & 4-P framework
│   └── Commercial_Market_Assessment_Report.md    # Comprehensive deep-dive assessment report
├── docs/                                         # Technical Reference Documentation
│   ├── Data_Dictionary.md                        # Table schemas & field definitions
│   └── Methodology_and_Assumptions.md            # Mathematical models & epidemiology sources
└── images/                                       # Generated Visual Assets & Diagrams
    ├── dashboard_overview.png                    # TAM/SAM/SOM sizing trajectory plot
    ├── patient_flow_funnel.png                   # Patient journey conversion funnel
    └── market_share_matrix.png                   # Price per cycle vs brand revenue matrix
```

---

## 5. Quantitative Methodology & Market Sizing

### 5.1 Market Sizing Conversion Cascade
The market sizing model uses a deterministic patient flow cascade:

$$\text{TAM Volume} = \text{National Incident Cases}(t)$$
$$\text{Diagnosed Volume} = \text{TAM Volume} \times \text{Diagnostic Rate}(t)$$
$$\text{Advanced Stage III/IV} = \text{Diagnosed Volume} \times 76.5\%$$
$$\text{SAM Volume} = \text{Advanced Stage} \times 82.0\% \quad (\text{Medically Fit 1L Systemic})$$
$$\text{SOM Addressable Pool} = \text{SAM Volume} \times 46.0\% \quad (\text{CLDN18.2 High/Moderate})$$

### 5.2 5-Year Financial Sizing Trajectory (2024–2030)

| Year | TAM (₹ Cr) | TAM ($ M) | SAM (₹ Cr) | SAM ($ M) | SOM Revenue (₹ Cr) | SOM Revenue ($ M) | Market Share in SAM (%) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2024** | ₹2,555.0 | $30.6M | ₹849.4 | $10.2M | ₹0.0 | $0.0M | 0.0% |
| **2025** | ₹2,625.0 | $31.4M | ₹908.4 | $10.9M | ₹168.2 | $2.0M | 8.0% |
| **2026** | ₹2,698.5 | $32.3M | ₹965.2 | $11.6M | ₹236.5 | $2.8M | 13.5% |
| **2027** | ₹2,775.5 | $33.2M | ₹1,020.1 | $12.2M | ₹315.8 | $3.8M | 19.0% |
| **2028** | ₹2,856.0 | $34.2M | ₹1,073.2 | $12.9M | ₹402.1 | $4.8M | 24.5% |
| **2029** | ₹2,940.0 | $35.2M | ₹1,124.5 | $13.5M | ₹489.2 | $5.9M | 30.0% |
| **2030** | ₹3,015.4 | $36.1M | ₹1,172.7 | $14.0M | ₹569.5 | $6.8M | 35.0% |

---

## 6. Visual Analytics & Dashboard Preview

### Patient Journey Conversion Funnel
![Patient Flow Funnel](images/patient_flow_funnel.png)

### TAM / SAM / SOM Financial Sizing Trajectory
![Dashboard Overview](images/dashboard_overview.png)

### Competitor Pricing vs Revenue Positioning Matrix
![Market Share Matrix](images/market_share_matrix.png)

---

## 7. Key Business Insights
1. **High Geographical Clustering**: The **Northeast Cluster** (Mizoram ASR: 48.2 per 100k, Sikkim: 32.5) and **South Cluster** (Tamil Nadu, Kerala, Karnataka) account for **47.7% of total national incident cases**. Commercial field teams must be disproportionately deployed in these high-burden hubs.
2. **Substantial Unmet Targetable Need**: **46% of advanced gastric cancer patients** express targetable levels of Claudin 18.2 ($\ge 40\%$ cell membrane staining), representing an untapped commercial segment larger than HER2+ (~17%).
3. **Diagnostic Infrastructure Bottleneck**: Only **52.5% of Tier-2 regional hospitals** currently possess in-house IHC lab testing facilities for biomarker screening, necessitating co-marketing diagnostic partnerships.
4. **Moderate Competitive Concentration**: Market HHI score of **1,893** indicates room for a first-in-class targeted entry to establish leadership without facing single-monopolist dominance.

---

## 8. Strategic Business Recommendations

### 1. Targeted Account Rollout (Northeast & Tier-1 Metro Focus)
Prioritize commercial launch across **55 Tier-1 Comprehensive Cancer Centers** (CCCs) handling over 60% of targeted systemic therapy prescriptions in India.

### 2. Companion Diagnostic (CDx) Co-Marketing
Partner with top national diagnostic chains (Dr. Lal PathLabs, Metropolis, SRL) to co-subsidize CLDN18.2 IHC screening test kits, expanding diagnostic penetration from 18% to 45% by 2027.

### 3. Tiered Patient Access Program (PAP)
Introduce a **"Buy 2 Cycles, Get 1 Free"** assistance program for self-pay out-of-pocket patients to reduce annual therapy expenditure from ₹19.2 Lakhs to **₹12.8 Lakhs/year**.

---

## 9. Quick Start & Execution Guide

### Prerequisites
- Python 3.14+ installed.

### Installation & Execution
```bash
# 1. Clone repository
git clone https://github.com/your-username/Commercial-Market-Assessment-Gastric-Cancer.git
cd Commercial-Market-Assessment-Gastric-Cancer

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate raw data & execute ETL pipeline
python src/data_generator.py
python src/etl_pipeline.py

# 4. Run analytical engines & generate visual assets
python src/market_sizing_engine.py
python src/competitor_analysis.py
python src/regional_patient_segmentation.py
python generate_visual_assets.py

# 5. Launch Jupyter analytical notebooks
jupyter notebook notebooks/
```

---

## 10. Document References & Further Reading
- [IQVIA Executive Summary](reports/Executive_Summary_IQVIA.md)
- [Strategic Launch Recommendations](reports/Strategic_Business_Recommendations.md)
- [Full Commercial Market Assessment Report](reports/Commercial_Market_Assessment_Report.md)
- [Data Dictionary](docs/Data_Dictionary.md)
- [Methodology & Assumptions](docs/Methodology_and_Assumptions.md)
- [Power BI DAX Measures Specification](dashboard/PowerBI_Data_Model_and_DAX.md)
