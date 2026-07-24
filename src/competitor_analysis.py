"""
Competitor Analysis & Pricing Dynamics Engine (India Gastric Cancer Market)

Calculates:
- Brand Market Share (Revenue & Patient Volume) across 2021-2024.
- Herfindahl-Hirschman Index (HHI) for market concentration.
- Pricing Differentials (INR & USD) & Cost per cycle.
- Competitive positioning matrix (Targeted vs Chemotherapy vs Immunotherapy).

Author: Senior Healthcare Analytics Consultant (IQVIA Practice Lead)
"""

import os
import sqlite3
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "processed", "gastric_cancer_commercial.db")


class CompetitorAnalysisEngine:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def calculate_brand_market_shares(self, year=2024):
        """Calculates revenue and volume market shares for all brands in a given year."""
        conn = self.get_connection()
        query = f"""
            SELECT 
                Brand_Name,
                Molecule,
                Manufacturer,
                Annual_Revenue_INR_Crores,
                Annual_Revenue_USD_Millions,
                Treated_Patient_Volume
            FROM fact_competitor_sales
            WHERE Year = {year} AND Brand_Name != 'NovaGast-CLDN (Our Asset)'
            ORDER BY Annual_Revenue_INR_Crores DESC;
        """
        df = pd.read_sql_query(query, conn)
        conn.close()

        total_rev = df["Annual_Revenue_INR_Crores"].sum()
        total_vol = df["Treated_Patient_Volume"].sum()

        df["Revenue_Market_Share_Pct"] = round((df["Annual_Revenue_INR_Crores"] / total_rev) * 100, 2)
        df["Volume_Market_Share_Pct"] = round((df["Treated_Patient_Volume"] / total_vol) * 100, 2)

        # Calculate Herfindahl-Hirschman Index (HHI)
        hhi = int((df["Revenue_Market_Share_Pct"] ** 2).sum())

        return df, hhi, total_rev

    def get_pricing_landscape_matrix(self):
        """Compares list price per cycle and annual cost of therapy across brands."""
        conn = self.get_connection()
        query = """
            SELECT 
                Brand_Name,
                Molecule,
                Manufacturer,
                Line_Of_Therapy,
                Biomarker_Target,
                List_Price_INR_Per_Cycle,
                List_Price_USD_Per_Cycle,
                Cycles_Per_Year,
                Annual_Therapy_Cost_INR,
                Annual_Therapy_Cost_USD,
                Patent_Status
            FROM dim_therapies
            ORDER BY Annual_Therapy_Cost_INR DESC;
        """
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df


if __name__ == "__main__":
    engine = CompetitorAnalysisEngine()
    df_share, hhi, total_rev = engine.calculate_brand_market_shares(2024)
    print(f"=== 2024 India Gastric Cancer Market Share (Total Rev: ₹{total_rev:.2f} Cr | HHI Index: {hhi}) ===")
    print(df_share[["Brand_Name", "Annual_Revenue_INR_Crores", "Revenue_Market_Share_Pct", "Volume_Market_Share_Pct"]])

    print("\n=== Pricing & Therapeutics Matrix ===")
    df_pricing = engine.get_pricing_landscape_matrix()
    print(df_pricing[["Brand_Name", "Line_Of_Therapy", "Annual_Therapy_Cost_INR", "Annual_Therapy_Cost_USD"]])
