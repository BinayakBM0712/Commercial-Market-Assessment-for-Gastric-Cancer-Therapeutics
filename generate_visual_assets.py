"""
Generates high-resolution visualization plots for README and documentation artifact embedding.
"""

import os
import sqlite3
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(BASE_DIR, "images")
DB_PATH = os.path.join(BASE_DIR, "data", "processed", "gastric_cancer_commercial.db")
os.makedirs(IMAGES_DIR, exist_ok=True)

# Set high-quality styling suitable for executive reports
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.sans-serif'] = 'Helvetica'
plt.rcParams['axes.edgecolor'] = '#CBD5E1'
plt.rcParams['axes.linewidth'] = 1.2


def generate_funnel_chart():
    """Generates Patient Flow Funnel visualization."""
    stages = [
        "1. Incident Cases (TAM)",
        "2. Diagnosed Patients",
        "3. Advanced Stage (III/IV)",
        "4. Medically Fit 1L (SAM)",
        "5. Target Biomarker (SOM)",
        "6. Our Asset Captured"
    ]
    volumes = [73000, 38690, 29600, 24270, 11160, 892]

    plt.figure(figsize=(10, 6), dpi=300)
    colors = ['#0F172A', '#1E293B', '#334155', '#475569', '#0284C7', '#0EA5E9']

    bars = plt.barh(stages[::-1], volumes[::-1], color=colors[::-1], height=0.6)
    plt.title('India Gastric Cancer Patient Journey & Market Sizing Funnel (2024)', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Patient Volume', fontsize=12)

    for bar in bars:
        width = bar.get_width()
        plt.text(width + 1000, bar.get_y() + bar.get_height()/2, f'{width:,}',
                 va='center', ha='left', fontsize=11, fontweight='bold', color='#0F172A')

    plt.xlim(0, 85000)
    plt.tight_layout()
    funnel_path = os.path.join(IMAGES_DIR, "patient_flow_funnel.png")
    plt.savefig(funnel_path)
    plt.close()
    print(f"[IMAGE GEN] Saved: {funnel_path}")


def generate_dashboard_overview():
    """Generates TAM / SAM / SOM Trajectory plot."""
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT Year, TAM_INR_Crores, SAM_INR_Crores, SOM_Revenue_INR_Crores FROM fact_market_sizing_projections", conn)
    conn.close()

    plt.figure(figsize=(11, 6), dpi=300)
    plt.plot(df['Year'], df['TAM_INR_Crores'], marker='o', color='#0F172A', label='TAM (Total Addressable Market)', linewidth=2.8)
    plt.plot(df['Year'], df['SAM_INR_Crores'], marker='s', color='#0284C7', label='SAM (Serviceable Available Market)', linewidth=2.8)
    plt.plot(df['Year'], df['SOM_Revenue_INR_Crores'], marker='^', color='#10B981', label='SOM (Our Asset Peak Forecast)', linewidth=2.8)

    plt.title('India Gastric Cancer Commercial Opportunity Sizing (2024-2030 in INR Crores)', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Projection Year', fontsize=12)
    plt.ylabel('Value (INR Crores)', fontsize=12)
    plt.legend(frameon=True, facecolor='white', framealpha=0.9, fontsize=11)
    plt.grid(True, linestyle='--', alpha=0.5)

    for i, row in df.iterrows():
        if row['Year'] in [2024, 2027, 2030]:
            plt.annotate(f"₹{row['TAM_INR_Crores']:.0f}Cr", (row['Year'], row['TAM_INR_Crores']), textcoords="offset points", xytext=(0,10), ha='center', fontweight='bold')
            plt.annotate(f"₹{row['SOM_Revenue_INR_Crores']:.0f}Cr", (row['Year'], row['SOM_Revenue_INR_Crores']), textcoords="offset points", xytext=(0,10), ha='center', fontweight='bold', color='#10B981')

    plt.tight_layout()
    overview_path = os.path.join(IMAGES_DIR, "dashboard_overview.png")
    plt.savefig(overview_path)
    plt.close()
    print(f"[IMAGE GEN] Saved: {overview_path}")


def generate_market_share_matrix():
    """Generates Competitor Price vs Share Matrix plot."""
    conn = sqlite3.connect(DB_PATH)
    query = """
        SELECT 
            t.Brand_Name,
            t.List_Price_INR_Per_Cycle,
            s.Annual_Revenue_INR_Crores,
            s.Treated_Patient_Volume
        FROM dim_therapies t
        JOIN fact_competitor_sales s ON t.Brand_Name = s.Brand_Name
        WHERE s.Year = 2024 AND t.Brand_Name != 'NovaGast-CLDN (Our Asset)';
    """
    df = pd.read_sql_query(query, conn)
    conn.close()

    plt.figure(figsize=(11, 6), dpi=300)
    plt.scatter(df['List_Price_INR_Per_Cycle'], df['Annual_Revenue_INR_Crores'], 
                s=df['Treated_Patient_Volume']/5, alpha=0.7, color='#0284C7', edgecolors='#0F172A', linewidth=1.5)

    for _, row in df.iterrows():
        plt.annotate(row['Brand_Name'], (row['List_Price_INR_Per_Cycle'], row['Annual_Revenue_INR_Crores']),
                     xytext=(10, 5), textcoords='offset points', fontsize=11, fontweight='bold')

    plt.title('India Gastric Cancer Competitor Positioning: Price per Cycle vs Revenue (2024)', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('List Price per Cycle (INR)', fontsize=12)
    plt.ylabel('Annual Brand Revenue (INR Crores)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()

    matrix_path = os.path.join(IMAGES_DIR, "market_share_matrix.png")
    plt.savefig(matrix_path)
    plt.close()
    print(f"[IMAGE GEN] Saved: {matrix_path}")


if __name__ == "__main__":
    generate_funnel_chart()
    generate_dashboard_overview()
    generate_market_share_matrix()
