"""
Notebook Generator Script: Constructs 5 Industry-Grade Jupyter Notebooks (.ipynb)
for Gastric Cancer Commercial Assessment (India Market)
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTEBOOKS_DIR = os.path.join(BASE_DIR, "notebooks")
os.makedirs(NOTEBOOKS_DIR, exist_ok=True)


def create_notebook(filename, cells):
    """Helper to write a valid v4 Jupyter Notebook JSON file."""
    nb_content = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "codemirror_mode": {"name": "ipython", "version": 3},
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.11.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }

    filepath = os.path.join(NOTEBOOKS_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(nb_content, f, indent=2)
    print(f"[NOTEBOOK GEN] Successfully created: {filepath}")


def build_all_notebooks():
    # -------------------------------------------------------------------------
    # Notebook 1: Data Ingestion, ETL & Database Infrastructure Setup
    # -------------------------------------------------------------------------
    nb1_cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# 01. Data Ingestion, ETL Pipeline & Database Infrastructure\n",
                "### Commercial Market Assessment for Gastric Cancer Therapeutics (India Market)\n",
                "**IQVIA Healthcare Analytics Practice Lead**\n\n",
                "--- \n",
                "### Executive Objective:\n",
                "1. Load grounded public epidemiology data (GLOBOCAN 2022/2024, ICMR-NCDIR Registries).\n",
                "2. Perform data validation, missing value imputation, and USD/INR currency conversions.\n",
                "3. Build relational Star-Schema SQLite database (`gastric_cancer_commercial.db`).\n"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import os\n",
                "import sys\n",
                "import sqlite3\n",
                "import pandas as pd\n",
                "import numpy as np\n\n",
                "# Add root directory to sys.path\n",
                "sys.path.append(os.path.abspath('..'))\n",
                "from src.etl_pipeline import run_etl_pipeline\n\n",
                "print('All modules loaded successfully.')"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### Step 1: Execute End-to-End ETL Pipeline"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "run_etl_pipeline()"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### Step 2: Verify Processed Database Tables & Record Counts"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "db_path = '../data/processed/gastric_cancer_commercial.db'\n",
                "conn = sqlite3.connect(db_path)\n",
                "cursor = conn.cursor()\n\n",
                "cursor.execute(\"SELECT name FROM sqlite_master WHERE type='table';\")\n",
                "tables = cursor.fetchall()\n\n",
                "print('--- SQLite Database Tables ---')\n",
                "for t in tables:\n",
                "    tbl_name = t[0]\n",
                "    count = cursor.execute(f'SELECT COUNT(*) FROM {tbl_name}').fetchone()[0]\n",
                "    print(f'Table: {tbl_name:<35} | Record Count: {count}')\n",
                "conn.close()"
            ]
        }
    ]
    create_notebook("01_data_etl_and_database_setup.ipynb", nb1_cells)

    # -------------------------------------------------------------------------
    # Notebook 2: Exploratory Data Analysis (EDA) & Epidemiology Profiling
    # -------------------------------------------------------------------------
    nb2_cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# 02. Exploratory Data Analysis & Epidemiology Profiling\n",
                "### Gastric Cancer Disease Burden & Patient Demographics in India\n",
                "**IQVIA Healthcare Analytics Practice Lead**\n\n",
                "--- \n",
                "### Key Focus Areas:\n",
                "- Incident case trajectory (2021-2030).\n",
                "- Regional Age-Standardized Rate (ASR) geographic clusters.\n",
                "- Patient age & gender distributions.\n"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import os\n",
                "import sqlite3\n",
                "import pandas as pd\n",
                "import matplotlib.pyplot as plt\n",
                "import seaborn as sns\n\n",
                "db_path = '../data/processed/gastric_cancer_commercial.db'\n",
                "conn = sqlite3.connect(db_path)\n\n",
                "# Load Epidemiology data\n",
                "df_epi = pd.read_sql_query('SELECT * FROM fact_epidemiology_regional', conn)\n",
                "df_pts = pd.read_sql_query('SELECT * FROM fact_patient_cohorts', conn)\n",
                "conn.close()\n\n",
                "print(f'Loaded {len(df_epi)} regional registry records and {len(df_pts)} patient cohorts.')"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### Visualization 1: Regional Age-Standardized Incidence Rates (ASR) per 100k"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "plt.figure(figsize=(12, 6))\n",
                "sns.barplot(data=df_epi, x='State', y='ASR_Incidence_Male_Per_100k', hue='Region', dodge=False)\n",
                "plt.xticks(rotation=45, ha='right')\n",
                "plt.title('Gastric Cancer Male ASR Incidence Rate per 100,000 (ICMR Registries)')\n",
                "plt.ylabel('Male ASR per 100k')\n",
                "plt.tight_layout()\n",
                "plt.show()"
            ]
        }
    ]
    create_notebook("02_exploratory_data_analysis.ipynb", nb2_cells)

    # -------------------------------------------------------------------------
    # Notebook 3: Market Sizing, TAM/SAM/SOM Modeling & 5-Year Projections
    # -------------------------------------------------------------------------
    nb3_cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# 03. Market Sizing (TAM / SAM / SOM) & 5-Year Revenue Forecast\n",
                "### Quantitative Valuation of India Gastric Cancer Therapeutic Opportunity\n",
                "**IQVIA Healthcare Analytics Practice Lead**\n\n",
                "--- \n",
                "### Objectives:\n",
                "1. Model conversion cascade: Incident Population -> Diagnosed -> Advanced Stage -> SAM -> SOM.\n",
                "2. Evaluate 5-year CAGR growth trajectories (2024-2030).\n",
                "3. Perform multi-variable sensitivity analysis.\n"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import os\n",
                "import sys\n",
                "import pandas as pd\n",
                "import matplotlib.pyplot as plt\n\n",
                "sys.path.append(os.path.abspath('..'))\n",
                "from src.market_sizing_engine import MarketSizingEngine\n\n",
                "engine = MarketSizingEngine('../data/processed/gastric_cancer_commercial.db')\n",
                "df_sizing, metrics = engine.calculate_tam_sam_som_summary()\n",
                "print('=== Market Sizing Summary Metrics ===')\n",
                "for k, v in metrics.items():\n",
                "    print(f'{k}: {v}')"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### TAM / SAM / SOM Revenue Projections (2024 - 2030 in INR Crores)"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "plt.figure(figsize=(10, 5))\n",
                "plt.plot(df_sizing['Year'], df_sizing['TAM_INR_Crores'], marker='o', label='TAM (Total Addressable Market)', linewidth=2.5)\n",
                "plt.plot(df_sizing['Year'], df_sizing['SAM_INR_Crores'], marker='s', label='SAM (Serviceable Available Market)', linewidth=2.5)\n",
                "plt.plot(df_sizing['Year'], df_sizing['SOM_Revenue_INR_Crores'], marker='^', label='SOM (Lead Asset Forecast)', linewidth=2.5)\n",
                "plt.title('India Gastric Cancer Therapeutic Market Sizing Trajectory (2024-2030)')\n",
                "plt.xlabel('Year')\n",
                "plt.ylabel('Value (INR Crores)')\n",
                "plt.grid(True, linestyle='--', alpha=0.6)\n",
                "plt.legend()\n",
                "plt.tight_layout()\n",
                "plt.show()"
            ]
        }
    ]
    create_notebook("03_market_sizing_tam_sam_som.ipynb", nb3_cells)

    # -------------------------------------------------------------------------
    # Notebook 4: Competitor Landscape, Market Share & Pricing Dynamics
    # -------------------------------------------------------------------------
    nb4_cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# 04. Competitor Landscape & Pricing Dynamics\n",
                "### Benchmarking Existing Standard-of-Care & Pipeline Therapeutics\n",
                "**IQVIA Healthcare Analytics Practice Lead**\n\n",
                "--- \n",
                "### Key Deliverables:\n",
                "- Revenue & volume market share calculation.\n",
                "- Herfindahl-Hirschman Index (HHI) concentration score.\n",
                "- Annual cost of therapy benchmarking (INR & USD).\n"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import os\n",
                "import sys\n",
                "import pandas as pd\n",
                "import matplotlib.pyplot as plt\n\n",
                "sys.path.append(os.path.abspath('..'))\n",
                "from src.competitor_analysis import CompetitorAnalysisEngine\n\n",
                "comp_engine = CompetitorAnalysisEngine('../data/processed/gastric_cancer_commercial.db')\n",
                "df_share, hhi, total_rev = comp_engine.calculate_brand_market_shares(2024)\n",
                "print(f'2024 Market Concentration HHI Index: {hhi}')\n",
                "df_share"
            ]
        }
    ]
    create_notebook("04_competitor_landscape_and_pricing.ipynb", nb4_cells)

    # -------------------------------------------------------------------------
    # Notebook 5: Patient Segmentation & Regional Infrastructure Clusters
    # -------------------------------------------------------------------------
    nb5_cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# 05. Patient Biomarker Segmentation & Regional Infrastructure\n",
                "### Sub-population Stratification & Hospital Account Prioritization\n",
                "**IQVIA Healthcare Analytics Practice Lead**\n\n",
                "--- \n",
                "### Analytical Focus:\n",
                "- Targetable biomarker overlaps (CLDN18.2, HER2+, PD-L1 CPS>=5).\n",
                "- Hospital Tier distribution & Key Account Management (KAM) targeting.\n"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import os\n",
                "import sys\n",
                "import pandas as pd\n",
                "import seaborn as sns\n",
                "import matplotlib.pyplot as plt\n\n",
                "sys.path.append(os.path.abspath('..'))\n",
                "from src.regional_patient_segmentation import RegionalSegmentationEngine\n\n",
                "reg_engine = RegionalSegmentationEngine('../data/processed/gastric_cancer_commercial.db')\n",
                "df_hosp = reg_engine.analyze_hospital_account_prioritization()\n",
                "df_hosp"
            ]
        }
    ]
    create_notebook("05_patient_segmentation_and_regional_clusters.ipynb", nb5_cells)

    print("=== All 5 Jupyter Notebooks Successfully Built in notebooks/ ===")


if __name__ == "__main__":
    build_all_notebooks()
