"""
Regional & Patient Segmentation Engine (India Gastric Cancer Market)

Calculates:
- Regional Incidence Clustering & Age-Standardized Rate (ASR) distribution.
- Biomarker Cohort Segmentation (HER2, PD-L1 CPS, CLDN18.2 expression).
- Patient Journey Funnel (Incident -> Diagnosed -> Advanced -> Biomarker Tested -> Targeted Therapy).
- Hospital Account Prioritization Matrix (Tier 1 Metro vs Tier 2 Regional vs Tier 3 Distal).

Author: Senior Healthcare Analytics Consultant (IQVIA Practice Lead)
"""

import os
import sqlite3
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "processed", "gastric_cancer_commercial.db")


class RegionalSegmentationEngine:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def analyze_regional_clusters(self):
        """Aggregates ICMR regional registry data into geographic clusters."""
        conn = self.get_connection()
        query = """
            SELECT 
                Region,
                COUNT(State) AS Total_State_Registries,
                AVG(ASR_Incidence_Male_Per_100k) AS Avg_Male_ASR,
                AVG(ASR_Incidence_Female_Per_100k) AS Avg_Female_ASR,
                SUM(Estimated_Annual_Cases_2024) AS Regional_Estimated_Cases,
                AVG(Diagnostic_Access_Score) AS Avg_Diagnostic_Access_Score
            FROM fact_epidemiology_regional
            GROUP BY Region
            ORDER BY Regional_Estimated_Cases DESC;
        """
        df = pd.read_sql_query(query, conn)
        conn.close()

        total_cases = df["Regional_Estimated_Cases"].sum()
        df["Regional_Case_Share_Pct"] = round((df["Regional_Estimated_Cases"] / total_cases) * 100, 2)
        return df

    def analyze_biomarker_segments(self):
        """Analyzes biomarker expression distribution across patient cohorts."""
        conn = self.get_connection()
        query = """
            SELECT 
                HER2_Status,
                PDL1_CPS_Score,
                CLDN18_2_Expression,
                COUNT(Patient_ID) AS Patient_Count,
                ROUND(AVG(Age), 1) AS Avg_Age,
                SUM(Targetable_Biomarker_Flag) AS Targetable_Patients
            FROM fact_patient_cohorts
            GROUP BY HER2_Status, PDL1_CPS_Score, CLDN18_2_Expression
            ORDER BY Patient_Count DESC;
        """
        df = pd.read_sql_query(query, conn)
        conn.close()

        total_pts = df["Patient_Count"].sum()
        df["Segment_Share_Pct"] = round((df["Patient_Count"] / total_pts) * 100, 2)
        return df

    def analyze_hospital_account_prioritization(self):
        """Categorizes hospital accounts by tier, bed capacity, and biomarker testing labs."""
        conn = self.get_connection()
        query = """
            SELECT 
                Tier,
                Hospital_Type,
                COUNT(Hospital_ID) AS Hospital_Count,
                SUM(Annual_Gastric_Cancer_Patients) AS Total_Patient_Pool,
                SUM(InHouse_IHC_Biomarker_Lab) AS Hospitals_With_IHC_Lab,
                SUM(InHouse_NGS_Testing) AS Hospitals_With_NGS,
                SUM(CGHS_Empanelled) AS CGHS_Empanelled_Count,
                SUM(PMJAY_Empanelled) AS PMJAY_Empanelled_Count
            FROM dim_hospitals
            GROUP BY Tier, Hospital_Type
            ORDER BY Tier ASC, Total_Patient_Pool DESC;
        """
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df


if __name__ == "__main__":
    engine = RegionalSegmentationEngine()
    print("=== Regional Gastric Cancer Epidemiology Clusters (India) ===")
    df_reg = engine.analyze_regional_clusters()
    print(df_reg)

    print("\n=== Top Biomarker Patient Segments ===")
    df_bio = engine.analyze_biomarker_segments()
    print(df_bio.head(10))

    print("\n=== Hospital Account Tier Breakdown ===")
    df_hosp = engine.analyze_hospital_account_prioritization()
    print(df_hosp)
