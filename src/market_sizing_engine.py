"""
Market Sizing Engine for Gastric Cancer Therapeutics (India Market)

Calculates:
- Total Addressable Market (TAM): Entire incident/prevalent gastric cancer patient population * annual therapy benchmark cost.
- Serviceable Available Market (SAM): Diagnosed, advanced-stage (Stage III/IV) patients medically fit for systemic therapy.
- Serviceable Obtainable Market (SOM): Target biomarker positive (CLDN18.2 / HER2+ / PD-L1+) accessible via key oncology accounts.
- 5-Year CAGR (Compound Annual Growth Rate) calculations.
- Sensitivity Analysis across Diagnostic Access Rates & Pricing Tiers.

Author: Senior Healthcare Analytics Consultant (IQVIA Practice Lead)
"""

import os
import sqlite3
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "processed", "gastric_cancer_commercial.db")
USD_INR_EXCHANGE_RATE = 83.50


class MarketSizingEngine:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def calculate_tam_sam_som_summary(self):
        """Fetches and summarizes TAM, SAM, SOM projections across 2024-2030."""
        conn = self.get_connection()
        query = "SELECT * FROM fact_market_sizing_projections ORDER BY Year ASC;"
        df = pd.read_sql_query(query, conn)
        conn.close()

        # Calculate CAGR (2024 to 2030)
        tam_2024 = df.loc[df["Year"] == 2024, "TAM_INR_Crores"].values[0]
        tam_2030 = df.loc[df["Year"] == 2030, "TAM_INR_Crores"].values[0]
        tam_cagr = ((tam_2030 / tam_2024) ** (1 / 6) - 1) * 100

        sam_2024 = df.loc[df["Year"] == 2024, "SAM_INR_Crores"].values[0]
        sam_2030 = df.loc[df["Year"] == 2030, "SAM_INR_Crores"].values[0]
        sam_cagr = ((sam_2030 / sam_2024) ** (1 / 6) - 1) * 100

        som_2025 = df.loc[df["Year"] == 2025, "SOM_Revenue_INR_Crores"].values[0]
        som_2030 = df.loc[df["Year"] == 2030, "SOM_Revenue_INR_Crores"].values[0]
        som_cagr = ((som_2030 / max(0.1, som_2025)) ** (1 / 5) - 1) * 100

        summary_metrics = {
            "TAM_2024_INR_Crores": tam_2024,
            "TAM_2030_INR_Crores": tam_2030,
            "TAM_CAGR_Pct": round(tam_cagr, 2),
            "SAM_2024_INR_Crores": sam_2024,
            "SAM_2030_INR_Crores": sam_2030,
            "SAM_CAGR_Pct": round(sam_cagr, 2),
            "SOM_2025_Peak_Launch_INR_Crores": som_2025,
            "SOM_2030_Peak_Revenue_INR_Crores": som_2030,
            "SOM_CAGR_Pct": round(som_cagr, 2)
        }
        return df, summary_metrics

    def run_sensitivity_analysis(self, base_year=2026):
        """Performs multi-variable sensitivity analysis altering diagnostic rates & pricing."""
        diag_rates = [0.45, 0.55, 0.65, 0.75]  # Diagnostic penetration
        price_multipliers = [0.80, 1.00, 1.20]  # Pricing sensitivity (+/- 20%)

        base_incident = 77100
        base_annual_cost_inr = 1920000  # Lead asset pricing 19.2 Lakhs INR/yr

        results = []
        for diag in diag_rates:
            for pm in price_multipliers:
                effective_price = base_annual_cost_inr * pm
                diagnosed_pts = int(base_incident * diag)
                advanced_pts = int(diagnosed_pts * 0.76)
                fit_pts = int(advanced_pts * 0.82)
                cldn_targetable = int(fit_pts * 0.46)
                captured_pts = int(cldn_targetable * 0.20)  # 20% steady share

                rev_inr_cr = round((captured_pts * effective_price) / 10000000, 2)
                rev_usd_m = round((rev_inr_cr * 10000000 / USD_INR_EXCHANGE_RATE) / 1000000, 2)

                results.append({
                    "Diagnostic_Penetration_Pct": int(diag * 100),
                    "Pricing_Tier_Modifier": f"{int(pm*100)}%",
                    "Annual_Price_INR": effective_price,
                    "Captured_Patient_Volume": captured_pts,
                    "Projected_Revenue_INR_Crores": rev_inr_cr,
                    "Projected_Revenue_USD_Millions": rev_usd_m
                })

        return pd.DataFrame(results)


if __name__ == "__main__":
    engine = MarketSizingEngine()
    df_proj, metrics = engine.calculate_tam_sam_som_summary()
    print("=== TAM / SAM / SOM Summary Metrics ===")
    for k, v in metrics.items():
        print(f"  {k}: {v}")

    print("\n=== Sensitivity Analysis Matrix ===")
    df_sens = engine.run_sensitivity_analysis()
    print(df_sens.head(12))
