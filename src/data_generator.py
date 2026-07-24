"""
Data Generator Script for Gastric Cancer Commercial Assessment (India Market)

Grounded in Public Epidemiology Sources:
- GLOBOCAN 2022 / 2024 India Gastric Cancer Statistics (Incidence: ~70,000 cases/yr; 5-yr Prevalence: ~120,000)
- ICMR-NCDIR Population-Based Cancer Registries (PBCR) India (High incidence in Northeast: Mizoram, Sikkim; Southern: Tamil Nadu, Kerala, Karnataka)
- World Bank & National Health Authority India Infrastructure metrics (Hospital beds, Insurance coverage via PM-JAY/CGHS/Private)

Synthetic Commercial Layer:
- Competitor brand sales, pricing per cycle (INR/USD), line-of-therapy splits, biomarker profiles (HER2+, PD-L1 CPS, CLDN18.2+), patient journey milestones.

Author: Senior Healthcare Analytics Consultant (IQVIA Practice Lead)
"""

import os
import sqlite3
import numpy as np
import pandas as pd

# Set random seed for reproducibility across consultant teams
np.random.seed(42)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA_DIR = os.path.join(BASE_DIR, "data", "raw")
PROCESSED_DATA_DIR = os.path.join(BASE_DIR, "data", "processed")

os.makedirs(RAW_DATA_DIR, exist_ok=True)
os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)


def generate_globocan_epidemiology_raw():
    """Generates benchmark epidemiology dataset based on GLOBOCAN & WHO India estimates."""
    data = {
        "Year": [2021, 2022, 2023, 2024, 2025, 2026, 2027, 2028, 2029, 2030],
        "Total_Population_Millions": [1408.0, 1417.2, 1428.6, 1441.9, 1455.0, 1468.0, 1481.0, 1494.0, 1507.0, 1520.0],
        "Incident_Cases_Total": [67500, 69200, 71100, 73000, 75000, 77100, 79300, 81600, 84000, 86500],
        "Incident_Cases_Male": [45225, 46364, 47637, 48910, 50250, 51657, 53131, 54672, 56280, 57955],
        "Incident_Cases_Female": [22275, 22836, 23463, 24090, 24750, 25443, 26169, 26928, 27720, 28545],
        "Five_Year_Prevalence_Cases": [114750, 117640, 120870, 124100, 127500, 131070, 134810, 138720, 142800, 147050],
        "Annual_Mortality_Cases": [58050, 59512, 61146, 62780, 64500, 66306, 68198, 70176, 72240, 74390],
        "Age_Standardized_Incidence_Rate_Per_100k": [5.1, 5.2, 5.2, 5.3, 5.3, 5.4, 5.4, 5.5, 5.5, 5.6],
        "Diagnosed_Rate_Pct": [48.5, 50.0, 51.5, 53.0, 54.5, 56.0, 57.5, 59.0, 60.5, 62.0],
        "Advanced_Stage_III_IV_Pct": [78.0, 77.5, 77.0, 76.5, 76.0, 75.5, 75.0, 74.5, 74.0, 73.5]
    }
    df = pd.DataFrame(data)
    filepath = os.path.join(RAW_DATA_DIR, "globocan_india_gastric_cancer_2022_2024.csv")
    df.to_csv(filepath, index=False)
    print(f"[DATA GEN] Created: {filepath}")
    return df


def generate_icmr_regional_registry_raw():
    """Generates ICMR-NCDIR state/registry-level epidemiology data for Indian regions."""
    regions_data = [
        # Region, State, Registry_Location, ASR_Incidence_Male, ASR_Incidence_Female, Estimated_Annual_Cases, Diagnostic_Access_Score (1-10)
        ("Northeast", "Mizoram", "Aizawl District", 48.2, 24.1, 3850, 6.2),
        ("Northeast", "Sikkim", "Sikkim State", 32.5, 16.8, 2410, 6.0),
        ("Northeast", "Assam", "Kamrup Urban (Guwahati)", 18.4, 9.2, 6800, 7.1),
        ("Northeast", "Nagaland", "Kohima District", 21.1, 11.3, 1950, 5.5),
        ("South", "Tamil Nadu", "Chennai PBCR", 11.2, 5.6, 9850, 8.8),
        ("South", "Karnataka", "Bengaluru PBCR", 9.8, 4.9, 8700, 8.9),
        ("South", "Kerala", "Thiruvananthapuram PBCR", 10.4, 5.1, 6200, 9.1),
        ("South", "Telangana & AP", "Hyderabad PBCR", 8.9, 4.2, 7900, 8.2),
        ("West", "Maharashtra", "Mumbai PBCR", 7.5, 3.8, 10200, 9.2),
        ("West", "Gujarat", "Ahmedabad PBCR", 6.2, 3.1, 6400, 8.1),
        ("North", "Delhi NCR", "Delhi Urban PBCR", 8.1, 4.0, 5800, 9.4),
        ("North", "Punjab & Haryana", "Chandigarh / Sangrur", 7.8, 3.9, 5100, 7.8),
        ("North", "Uttar Pradesh", "Varanasi / Lucknow", 5.9, 2.9, 9900, 6.5),
        ("East", "West Bengal", "Kolkata PBCR", 8.5, 4.2, 8100, 8.0),
        ("East", "Bihar & Jharkhand", "Patna Regional", 5.1, 2.5, 6800, 5.8)
    ]
    columns = [
        "Region", "State", "Registry_Location", "ASR_Incidence_Male_Per_100k",
        "ASR_Incidence_Female_Per_100k", "Estimated_Annual_Cases_2024", "Diagnostic_Access_Score"
    ]
    df = pd.DataFrame(regions_data, columns=columns)
    filepath = os.path.join(RAW_DATA_DIR, "icmr_ncdir_regional_registry_data.csv")
    df.to_csv(filepath, index=False)
    print(f"[DATA GEN] Created: {filepath}")
    return df


def generate_healthcare_infrastructure_raw():
    """Generates hospital infrastructure and market access dataset across Indian tiers."""
    hospitals = []
    hospital_types = ["Comprehensive Cancer Center (CCC)", "Multi-Specialty Private Tertiary", "Government Medical College & Hospital", "Regional Cancer Center (RCC)"]
    regions = ["North", "South", "East", "West", "Northeast"]
    tiers = ["Tier 1 Metro", "Tier 2 Regional", "Tier 3 Distal"]

    hosp_id = 1001
    for r in regions:
        # Generates ~150 key oncology hospital accounts
        n_hosp = 35 if r in ["South", "West"] else (30 if r in ["North", "East"] else 20)
        for i in range(n_hosp):
            h_type = np.random.choice(hospital_types, p=[0.25, 0.40, 0.20, 0.15])
            tier = np.random.choice(tiers, p=[0.50, 0.35, 0.15]) if h_type != "Regional Cancer Center (RCC)" else "Tier 2 Regional"
            beds = np.random.randint(150, 1200) if tier == "Tier 1 Metro" else np.random.randint(80, 500)
            oncologists = np.random.randint(8, 45) if tier == "Tier 1 Metro" else np.random.randint(2, 12)
            annual_gastric_pts = np.random.randint(150, 950) if tier == "Tier 1 Metro" else np.random.randint(30, 250)
            cghs_empanelled = np.random.choice([1, 0], p=[0.7, 0.3])
            pmjay_empanelled = np.random.choice([1, 0], p=[0.4 if tier == "Tier 1 Metro" else 0.85, 0.6 if tier == "Tier 1 Metro" else 0.15])
            has_ihc_lab = np.random.choice([1, 0], p=[0.9, 0.1] if tier == "Tier 1 Metro" else [0.5, 0.5])
            has_ngs_testing = np.random.choice([1, 0], p=[0.75, 0.25] if tier == "Tier 1 Metro" else [0.15, 0.85])

            hospitals.append({
                "Hospital_ID": f"HOSP_IN_{hosp_id}",
                "Hospital_Name": f"{r} Regional Medical Hub {i+1} ({h_type.split()[0]})",
                "Region": r,
                "Hospital_Type": h_type,
                "Tier": tier,
                "Bed_Capacity": beds,
                "Medical_Oncologists_Count": oncologists,
                "Annual_Gastric_Cancer_Patients": annual_gastric_pts,
                "CGHS_Empanelled": cghs_empanelled,
                "PMJAY_Empanelled": pmjay_empanelled,
                "InHouse_IHC_Biomarker_Lab": has_ihc_lab,
                "InHouse_NGS_Testing": has_ngs_testing,
                "Avg_Monthly_Oncology_Bed_Occupancy_Pct": round(np.random.uniform(68.0, 94.0), 1)
            })
            hosp_id += 1

    df = pd.DataFrame(hospitals)
    filepath = os.path.join(RAW_DATA_DIR, "india_healthcare_infrastructure_raw.csv")
    df.to_csv(filepath, index=False)
    print(f"[DATA GEN] Created: {filepath}")
    return df


def generate_commercial_therapeutics_market_raw():
    """Generates commercial market metrics, competitor sales, brand prices, and patient journey cohorts."""
    # 1. Competitor Therapeutics Master
    therapies_data = [
        # Brand_Name, Molecule, Manufacturer, Launch_Year_India, Line_Of_Therapy, Biomarker_Target, List_Price_INR_Per_Cycle, Cycles_Per_Year, Patent_Status, Is_Biosimilar
        ("Herceptin / Ogivri", "Trastuzumab", "Roche / Biocon", 2012, "1L HER2+", "HER2 Positive (IHC 3+ / FISH+)", 45000, 18, "Off-Patent / Biosimilar", 1),
        ("Opdivo", "Nivolumab", "BMS", 2019, "1L / 2L IO", "PD-L1 CPS >= 5", 145000, 12, "Patented", 0),
        ("Keytruda", "Pembrolizumab", "MSD", 2018, "1L / 2L IO", "MSI-H / dMMR / PD-L1", 210000, 12, "Patented", 0),
        ("Cyramza", "Ramucirumab", "Eli Lilly", 2020, "2L Monotherapy/Combo", "VEGFR2", 125000, 14, "Patented", 0),
        ("XELOX / EOX Standard", "Capecitabine + Oxaliplatin", "Generic Multiple", 2005, "1L Chemo", "All / Biomarker Negative", 12000, 8, "Generic", 0),
        ("FLOT Regimen", "5-FU + Docetaxel + Oxaliplatin", "Generic Multiple", 2014, "Perioperative / 1L", 22000, 6, "Generic", 0),
        ("Vyloy (Pipeline Benchmark)", "Zolbetuximab", "Astellas / Target Launch", 2025, "1L Target CLDN18.2", 185000, 12, "Patented / Novel", 0),
        ("NovaGast-CLDN (Our Asset)", "NovaGastinib (CLDN18.2/HER2)", "Our Pharma Client", 2025, "1L Targeted Combination", 160000, 12, "Patented Lead Asset", 0)
    ]
    columns_th = [
        "Brand_Name", "Molecule", "Manufacturer", "Launch_Year_India", "Line_Of_Therapy",
        "Biomarker_Target", "List_Price_INR_Per_Cycle", "Cycles_Per_Year", "Patent_Status", "Is_Biosimilar"
    ]
    df_th = pd.DataFrame(therapies_data, columns=columns_th)
    filepath_th = os.path.join(RAW_DATA_DIR, "gastric_cancer_therapeutics_market_raw.csv")
    df_th.to_csv(filepath_th, index=False)

    # 2. Patient Cohort Simulation (10,000 granular patient record dataset)
    patient_records = []
    regions = ["North", "South", "East", "West", "Northeast"]
    genders = ["Male", "Female"]
    lines = ["1L (First-Line)", "2L (Second-Line)", "3L+ (Third-Line+)"]
    payer_types = ["Out-of-Pocket / Self-Pay", "Private Commercial Insurance", "CGHS / EHS Govt Scheme", "PM-JAY Ayushman Bharat"]

    for pid in range(1, 10001):
        region = np.random.choice(regions, p=[0.22, 0.32, 0.18, 0.20, 0.08])
        gender = np.random.choice(genders, p=[0.67, 0.33])
        age = int(np.random.normal(59, 11))
        age = max(28, min(88, age))

        stage = np.random.choice(["Stage I", "Stage II", "Stage III", "Stage IV Metastatic"], p=[0.06, 0.17, 0.35, 0.42])

        # Clinical Biomarkers
        her2_status = np.random.choice(["Positive", "Negative"], p=[0.17, 0.83])
        pdl1_cps = np.random.choice(["CPS < 1", "CPS 1-4", "CPS >= 5"], p=[0.45, 0.25, 0.30])
        cldn18_2_status = np.random.choice(["High (>=75%)", "Moderate (40-74%)", "Negative"], p=[0.24, 0.22, 0.54])

        diagnostic_delay_months = round(np.random.exponential(3.2), 1)
        payer = np.random.choice(payer_types, p=[0.48, 0.24, 0.14, 0.14])

        # Assigned Therapy based on Biomarker & Payer affordability
        if stage in ["Stage III", "Stage IV Metastatic"]:
            line = np.random.choice(lines, p=[0.62, 0.26, 0.12])
            if line == "1L (First-Line)":
                if cldn18_2_status in ["High (>=75%)", "Moderate (40-74%)"] and payer in ["Private Commercial Insurance", "CGHS / EHS Govt Scheme", "Out-of-Pocket / Self-Pay"]:
                    therapy = np.random.choice(["NovaGast-CLDN (Our Asset)", "Vyloy (Pipeline Benchmark)", "XELOX / EOX Standard"], p=[0.35, 0.25, 0.40])
                elif her2_status == "Positive" and payer != "PM-JAY Ayushman Bharat":
                    therapy = "Herceptin / Ogivri"
                elif pdl1_cps == "CPS >= 5" and payer in ["Private Commercial Insurance", "Out-of-Pocket / Self-Pay"]:
                    therapy = np.random.choice(["Opdivo", "Keytruda"], p=[0.55, 0.45])
                else:
                    therapy = np.random.choice(["XELOX / EOX Standard", "FLOT Regimen"], p=[0.70, 0.30])
            elif line == "2L (Second-Line)":
                therapy = np.random.choice(["Cyramza", "Opdivo", "FLOT Regimen"], p=[0.40, 0.30, 0.30])
            else:
                therapy = "XELOX / EOX Standard"
        else:
            line = "Neoadjuvant / Surgery"
            therapy = "FLOT Regimen"

        annual_spend_inr = np.random.randint(60000, 2200000) if therapy != "XELOX / EOX Standard" else np.random.randint(45000, 180000)

        patient_records.append({
            "Patient_ID": f"PT_IN_{pid:06d}",
            "Region": region,
            "Gender": gender,
            "Age": age,
            "Disease_Stage": stage,
            "HER2_Status": her2_status,
            "PDL1_CPS_Score": pdl1_cps,
            "CLDN18_2_Expression": cldn18_2_status,
            "Diagnostic_Delay_Months": diagnostic_delay_months,
            "Payer_Type": payer,
            "Treatment_Line": line,
            "Assigned_Therapy": therapy,
            "Annual_Therapy_Spend_INR": annual_spend_inr,
            "Adherence_Score_Pct": round(np.random.uniform(55.0, 98.0), 1)
        })

    df_pts = pd.DataFrame(patient_records)
    filepath_pts = os.path.join(RAW_DATA_DIR, "gastric_cancer_patient_cohorts_raw.csv")
    df_pts.to_csv(filepath_pts, index=False)
    print(f"[DATA GEN] Created: {filepath_th} and {filepath_pts}")

    return df_th, df_pts


if __name__ == "__main__":
    print("=== Generating Grounded Public + Synthetic Raw Datasets for IQVIA Commercial Assessment ===")
    generate_globocan_epidemiology_raw()
    generate_icmr_regional_registry_raw()
    generate_healthcare_infrastructure_raw()
    generate_commercial_therapeutics_market_raw()
    print("=== All Raw Datasets Successfully Generated in data/raw/ ===")
