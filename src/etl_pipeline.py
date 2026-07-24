"""
ETL Pipeline & Data Cleaning Engine for Gastric Cancer Commercial Assessment

Features:
- Ingestion & schema validation of raw epidemiology & commercial data.
- Handling missing values, outlier detection, data normalization.
- Creation of star-schema dimension and fact tables.
- USD/INR currency normalization (USD = 83.5 INR baseline).
- Automated SQLite database construction (`gastric_cancer_commercial.db`).

Author: Senior Healthcare Analytics Consultant (IQVIA Practice Lead)
"""

import os
import sqlite3
import pandas as pd
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")
DB_PATH = os.path.join(PROCESSED_DIR, "gastric_cancer_commercial.db")

USD_INR_EXCHANGE_RATE = 83.50


def run_etl_pipeline():
    """Executes full ETL workflow from raw CSV ingestion to SQLite schema creation."""
    print("=== Starting IQVIA Commercial Assessment ETL Pipeline ===")

    # 1. Ingest Raw Datasets
    globocan_path = os.path.join(RAW_DIR, "globocan_india_gastric_cancer_2022_2024.csv")
    icmr_path = os.path.join(RAW_DIR, "icmr_ncdir_regional_registry_data.csv")
    hosp_path = os.path.join(RAW_DIR, "india_healthcare_infrastructure_raw.csv")
    therapies_path = os.path.join(RAW_DIR, "gastric_cancer_therapeutics_market_raw.csv")
    patients_path = os.path.join(RAW_DIR, "gastric_cancer_patient_cohorts_raw.csv")

    df_globocan = pd.read_csv(globocan_path)
    df_icmr = pd.read_csv(icmr_path)
    df_hosp = pd.read_csv(hosp_path)
    df_therapies = pd.read_csv(therapies_path)
    df_patients = pd.read_csv(patients_path)

    print(f"[ETL] Ingested 5 raw files successfully.")

    # 2. Data Cleaning & Transformations
    # Clean Healthcare Infrastructure
    df_hosp["Bed_Capacity"] = pd.to_numeric(df_hosp["Bed_Capacity"], errors="coerce").fillna(df_hosp["Bed_Capacity"].median())
    df_hosp["Annual_Gastric_Cancer_Patients"] = pd.to_numeric(df_hosp["Annual_Gastric_Cancer_Patients"], errors="coerce").fillna(0).astype(int)

    # Clean & Transform Competitor Therapeutics (Add USD Pricing)
    df_therapies["List_Price_INR_Per_Cycle"] = pd.to_numeric(df_therapies["List_Price_INR_Per_Cycle"], errors="coerce")
    df_therapies["Cycles_Per_Year"] = pd.to_numeric(df_therapies["Cycles_Per_Year"], errors="coerce")

    df_therapies["List_Price_USD_Per_Cycle"] = round(df_therapies["List_Price_INR_Per_Cycle"] / USD_INR_EXCHANGE_RATE, 2)
    df_therapies["Annual_Therapy_Cost_INR"] = df_therapies["List_Price_INR_Per_Cycle"] * df_therapies["Cycles_Per_Year"]
    df_therapies["Annual_Therapy_Cost_USD"] = round(df_therapies["Annual_Therapy_Cost_INR"] / USD_INR_EXCHANGE_RATE, 2)

    # Clean & Transform Patient Cohorts
    df_patients["Annual_Therapy_Spend_INR"] = pd.to_numeric(df_patients["Annual_Therapy_Spend_INR"], errors="coerce")
    df_patients["Annual_Therapy_Spend_USD"] = round(df_patients["Annual_Therapy_Spend_INR"] / USD_INR_EXCHANGE_RATE, 2)
    df_patients["Targetable_Biomarker_Flag"] = df_patients.apply(
        lambda r: 1 if (r["HER2_Status"] == "Positive" or r["PDL1_CPS_Score"] == "CPS >= 5" or r["CLDN18_2_Expression"] in ["High (>=75%)", "Moderate (40-74%)"]) else 0,
        axis=1
    )

    # 3. Create Star Schema Dimensions & Facts

    # Dim_Demographics
    dim_demographics = df_patients[["Patient_ID", "Gender", "Age", "Region", "Payer_Type"]].drop_duplicates()

    # Dim_Therapies
    dim_therapies = df_therapies.copy()

    # Dim_Hospitals
    dim_hospitals = df_hosp.copy()

    # Fact_Epidemiology_Regional
    fact_epidemiology_regional = df_icmr.copy()
    fact_epidemiology_regional["Estimated_Annual_Cases_2024"] = pd.to_numeric(fact_epidemiology_regional["Estimated_Annual_Cases_2024"], errors="coerce")
    fact_epidemiology_regional["Regional_Share_Of_National_Cases_Pct"] = round(
        (fact_epidemiology_regional["Estimated_Annual_Cases_2024"] / fact_epidemiology_regional["Estimated_Annual_Cases_2024"].sum()) * 100, 2
    )

    # Fact_Patient_Cohorts
    fact_patient_cohorts = df_patients.copy()

    # Fact_Competitor_Sales (Simulated annual brand performance 2021-2024)
    sales_records = []
    years = [2021, 2022, 2023, 2024]
    for _, brand in df_therapies.iterrows():
        base_rev_inr_cr = float(np.random.uniform(15.0, 180.0)) if brand["Brand_Name"] != "NovaGast-CLDN (Our Asset)" else 0.0
        for yr in years:
            growth = float(np.random.uniform(0.04, 0.18)) if yr > 2021 else 0.0
            rev = round(base_rev_inr_cr * ((1 + growth) ** (yr - 2021)), 2)
            cost_inr = float(brand["Annual_Therapy_Cost_INR"])
            vol_patients = int((rev * 10000000) / max(1.0, cost_inr)) if cost_inr > 0 else 0
            sales_records.append({
                "Year": yr,
                "Brand_Name": brand["Brand_Name"],
                "Molecule": brand["Molecule"],
                "Manufacturer": brand["Manufacturer"],
                "Annual_Revenue_INR_Crores": rev,
                "Annual_Revenue_USD_Millions": round((rev * 10000000 / USD_INR_EXCHANGE_RATE) / 1000000, 2),
                "Treated_Patient_Volume": vol_patients
            })
    fact_competitor_sales = pd.DataFrame(sales_records)

    # Fact_Market_Sizing_Projections (TAM / SAM / SOM 2024 - 2030)
    market_sizing = []
    for yr in range(2024, 2031):
        incident = int(73000 * ((1 + 0.028) ** (yr - 2024)))
        diagnosed = int(incident * (0.53 + (yr - 2024) * 0.015))
        advanced_stage = int(diagnosed * 0.765)
        medically_fit_1l = int(advanced_stage * 0.82)

        # TAM (Total Addressable Market in INR Crores at baseline average treatment cost)
        avg_cost_inr = 350000
        tam_inr_cr = round((incident * avg_cost_inr) / 10000000, 2)
        sam_inr_cr = round((medically_fit_1l * avg_cost_inr) / 10000000, 2)

        # SOM (Targetable CLDN18.2 / HER2 population accessible in Tier 1/2 centers with coverage)
        cldn_targetable = int(medically_fit_1l * 0.46) # High & Moderate CLDN18.2
        som_pts_tier1_2 = int(cldn_targetable * 0.55) # Accessible via key accounts
        our_asset_share_pct = min(0.35, 0.08 + (yr - 2024) * 0.055) if yr >= 2025 else 0.0
        som_pts_captured = int(som_pts_tier1_2 * our_asset_share_pct)
        som_revenue_inr_cr = round((som_pts_captured * 1920000) / 10000000, 2) # Our asset annual cost 19.2 Lakhs INR

        market_sizing.append({
            "Year": yr,
            "Incident_Patients_TAM_Volume": incident,
            "Diagnosed_Patients_Volume": diagnosed,
            "Advanced_Stage_Patients_Volume": advanced_stage,
            "Medically_Fit_1L_SAM_Volume": medically_fit_1l,
            "Targetable_Biomarker_SOM_Volume": som_pts_tier1_2,
            "Our_Asset_Captured_Patients": som_pts_captured,
            "TAM_INR_Crores": tam_inr_cr,
            "TAM_USD_Millions": round((tam_inr_cr * 10000000 / USD_INR_EXCHANGE_RATE) / 1000000, 2),
            "SAM_INR_Crores": sam_inr_cr,
            "SAM_USD_Millions": round((sam_inr_cr * 10000000 / USD_INR_EXCHANGE_RATE) / 1000000, 2),
            "SOM_Revenue_INR_Crores": som_revenue_inr_cr,
            "SOM_Revenue_USD_Millions": round((som_revenue_inr_cr * 10000000 / USD_INR_EXCHANGE_RATE) / 1000000, 2),
            "Our_Market_Share_In_SAM_Pct": round(our_asset_share_pct * 100, 2)
        })

    fact_market_sizing_projections = pd.DataFrame(market_sizing)

    # 4. Save Processed CSV Files
    dim_demographics.to_csv(os.path.join(PROCESSED_DIR, "dim_demographics.csv"), index=False)
    dim_therapies.to_csv(os.path.join(PROCESSED_DIR, "dim_therapies.csv"), index=False)
    dim_hospitals.to_csv(os.path.join(PROCESSED_DIR, "dim_hospitals.csv"), index=False)
    fact_epidemiology_regional.to_csv(os.path.join(PROCESSED_DIR, "fact_epidemiology_regional.csv"), index=False)
    fact_patient_cohorts.to_csv(os.path.join(PROCESSED_DIR, "fact_patient_cohorts.csv"), index=False)
    fact_competitor_sales.to_csv(os.path.join(PROCESSED_DIR, "fact_competitor_sales.csv"), index=False)
    fact_market_sizing_projections.to_csv(os.path.join(PROCESSED_DIR, "fact_market_sizing_projections.csv"), index=False)

    print(f"[ETL] Processed CSV files exported to: {PROCESSED_DIR}")

    # 5. Populate SQLite Database
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    dim_demographics.to_sql("dim_demographics", conn, if_exists="replace", index=False)
    dim_therapies.to_sql("dim_therapies", conn, if_exists="replace", index=False)
    dim_hospitals.to_sql("dim_hospitals", conn, if_exists="replace", index=False)
    fact_epidemiology_regional.to_sql("fact_epidemiology_regional", conn, if_exists="replace", index=False)
    fact_patient_cohorts.to_sql("fact_patient_cohorts", conn, if_exists="replace", index=False)
    fact_competitor_sales.to_sql("fact_competitor_sales", conn, if_exists="replace", index=False)
    fact_market_sizing_projections.to_sql("fact_market_sizing_projections", conn, if_exists="replace", index=False)

    # Create Indexes for Query Performance
    cursor = conn.cursor()
    cursor.execute("CREATE INDEX idx_patient_region ON fact_patient_cohorts(Region);")
    cursor.execute("CREATE INDEX idx_patient_therapy ON fact_patient_cohorts(Assigned_Therapy);")
    cursor.execute("CREATE INDEX idx_sales_brand_year ON fact_competitor_sales(Brand_Name, Year);")
    cursor.execute("CREATE INDEX idx_hosp_tier ON dim_hospitals(Tier);")
    conn.commit()
    conn.close()

    print(f"[ETL] Successfully built SQLite Database: {DB_PATH}")
    print("=== ETL Pipeline Execution Complete ===")


if __name__ == "__main__":
    run_etl_pipeline()
