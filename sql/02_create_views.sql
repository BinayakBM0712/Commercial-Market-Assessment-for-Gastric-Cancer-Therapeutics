-- ============================================================================
-- SQL Analytical Views Definition: Gastric Cancer Commercial Assessment
-- Database Engine: SQLite / ANSI SQL Compatible
-- Author: Senior Healthcare Analytics Consultant (IQVIA Practice Lead)
-- ============================================================================

DROP VIEW IF EXISTS vw_tam_sam_som_summary;
DROP VIEW IF EXISTS vw_competitor_market_share;
DROP VIEW IF EXISTS vw_biomarker_patient_segments;
DROP VIEW IF EXISTS vw_regional_hospital_capacity;
DROP VIEW IF EXISTS vw_treatment_cost_comparison;

-- ----------------------------------------------------------------------------
-- VIEW 1: TAM / SAM / SOM Funnel & Growth Trajectory View
-- ----------------------------------------------------------------------------
CREATE VIEW vw_tam_sam_som_summary AS
SELECT 
    Year,
    Incident_Patients_TAM_Volume AS TAM_Patients,
    Medically_Fit_1L_SAM_Volume AS SAM_Patients,
    Targetable_Biomarker_SOM_Volume AS SOM_Eligible_Patients,
    Our_Asset_Captured_Patients AS Captured_Patients,
    TAM_INR_Crores,
    TAM_USD_Millions,
    SAM_INR_Crores,
    SAM_USD_Millions,
    SOM_Revenue_INR_Crores,
    SOM_Revenue_USD_Millions,
    Our_Market_Share_In_SAM_Pct
FROM fact_market_sizing_projections;

-- ----------------------------------------------------------------------------
-- VIEW 2: Competitor Revenue & Volume Market Share (2024 Baseline)
-- ----------------------------------------------------------------------------
CREATE VIEW vw_competitor_market_share AS
WITH TotalMarket AS (
    SELECT 
        SUM(Annual_Revenue_INR_Crores) AS Total_Market_Rev_INR_Cr,
        SUM(Treated_Patient_Volume) AS Total_Market_Patients
    FROM fact_competitor_sales
    WHERE Year = 2024 AND Brand_Name != 'NovaGast-CLDN (Our Asset)'
)
SELECT 
    f.Brand_Name,
    f.Molecule,
    f.Manufacturer,
    f.Annual_Revenue_INR_Crores,
    f.Annual_Revenue_USD_Millions,
    f.Treated_Patient_Volume,
    ROUND((f.Annual_Revenue_INR_Crores / t.Total_Market_Rev_INR_Cr) * 100, 2) AS Revenue_Share_Pct,
    ROUND((CAST(f.Treated_Patient_Volume AS FLOAT) / t.Total_Market_Patients) * 100, 2) AS Volume_Share_Pct
FROM fact_competitor_sales f
CROSS JOIN TotalMarket t
WHERE f.Year = 2024 AND f.Brand_Name != 'NovaGast-CLDN (Our Asset)'
ORDER BY f.Annual_Revenue_INR_Crores DESC;

-- ----------------------------------------------------------------------------
-- VIEW 3: Patient Biomarker Distribution & Targetable Subgroups
-- ----------------------------------------------------------------------------
CREATE VIEW vw_biomarker_patient_segments AS
SELECT 
    HER2_Status,
    PDL1_CPS_Score,
    CLDN18_2_Expression,
    COUNT(Patient_ID) AS Total_Patient_Cohort,
    SUM(CASE WHEN Targetable_Biomarker_Flag = 1 THEN 1 ELSE 0 END) AS Biomarker_Positive_Count,
    ROUND(AVG(Age), 1) AS Mean_Age,
    ROUND(AVG(Diagnostic_Delay_Months), 1) AS Mean_Diagnostic_Delay
FROM fact_patient_cohorts
GROUP BY HER2_Status, PDL1_CPS_Score, CLDN18_2_Expression;

-- ----------------------------------------------------------------------------
-- VIEW 4: Regional Hospital Capacity & Diagnostic Access
-- ----------------------------------------------------------------------------
CREATE VIEW vw_regional_hospital_capacity AS
SELECT 
    Region,
    COUNT(Hospital_ID) AS Total_Hospitals,
    SUM(Bed_Capacity) AS Aggregate_Bed_Capacity,
    SUM(Medical_Oncologists_Count) AS Total_Oncologists,
    SUM(Annual_Gastric_Cancer_Patients) AS Total_Gastric_Cancer_Patients,
    SUM(InHouse_IHC_Biomarker_Lab) AS Hospitals_With_IHC_Lab,
    SUM(InHouse_NGS_Testing) AS Hospitals_With_NGS,
    SUM(PMJAY_Empanelled) AS PMJAY_Empanelled_Hospitals
FROM dim_hospitals
GROUP BY Region;

-- ----------------------------------------------------------------------------
-- VIEW 5: Treatment Pricing & Cost Benchmarking
-- ----------------------------------------------------------------------------
CREATE VIEW vw_treatment_cost_comparison AS
SELECT 
    Brand_Name,
    Molecule,
    Manufacturer,
    Line_Of_Therapy,
    Biomarker_Target,
    List_Price_INR_Per_Cycle,
    List_Price_USD_Per_Cycle,
    Annual_Therapy_Cost_INR,
    Annual_Therapy_Cost_USD,
    Patent_Status
FROM dim_therapies;
