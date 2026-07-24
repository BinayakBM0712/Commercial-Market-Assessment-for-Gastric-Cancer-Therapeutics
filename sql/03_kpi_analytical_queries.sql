-- ============================================================================
-- SQL Business KPI & Analytics Suite: Gastric Cancer Commercial Assessment
-- Database Engine: SQLite / ANSI SQL Compatible
-- Author: Senior Healthcare Analytics Consultant (IQVIA Practice Lead)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- QUERY 1: TAM, SAM, SOM 5-Year Financial Projection & Growth Cascade
-- KPI: Market Sizing Funnel & Revenue Opportunity
-- ----------------------------------------------------------------------------
SELECT 
    Year,
    Incident_Patients_TAM_Volume AS TAM_Incident_Cases,
    TAM_INR_Crores AS TAM_Value_INR_Cr,
    Medically_Fit_1L_SAM_Volume AS SAM_Eligible_Patients,
    SAM_INR_Crores AS SAM_Value_INR_Cr,
    Targetable_Biomarker_SOM_Volume AS SOM_Addressable_Patients,
    Our_Asset_Captured_Patients AS Captured_Patients,
    SOM_Revenue_INR_Crores AS Forecasted_Revenue_INR_Cr,
    SOM_Revenue_USD_Millions AS Forecasted_Revenue_USD_M,
    Our_Market_Share_In_SAM_Pct AS Market_Share_In_SAM_Pct
FROM fact_market_sizing_projections
ORDER BY Year ASC;

-- ----------------------------------------------------------------------------
-- QUERY 2: 2024 Brand Revenue & Volume Market Share + HHI Index
-- KPI: Competitor Market Share & Market Concentration
-- ----------------------------------------------------------------------------
WITH Sales2024 AS (
    SELECT 
        Brand_Name,
        Molecule,
        Manufacturer,
        Annual_Revenue_INR_Crores,
        Treated_Patient_Volume
    FROM fact_competitor_sales
    WHERE Year = 2024 AND Brand_Name != 'NovaGast-CLDN (Our Asset)'
),
MarketTotals AS (
    SELECT 
        SUM(Annual_Revenue_INR_Crores) AS Total_Rev,
        SUM(Treated_Patient_Volume) AS Total_Vol
    FROM Sales2024
)
SELECT 
    s.Brand_Name,
    s.Molecule,
    s.Manufacturer,
    s.Annual_Revenue_INR_Crores,
    ROUND((s.Annual_Revenue_INR_Crores / m.Total_Rev) * 100, 2) AS Rev_Share_Pct,
    s.Treated_Patient_Volume,
    ROUND((CAST(s.Treated_Patient_Volume AS FLOAT) / m.Total_Vol) * 100, 2) AS Vol_Share_Pct,
    ROUND((s.Annual_Revenue_INR_Crores / m.Total_Rev) * 100 * (s.Annual_Revenue_INR_Crores / m.Total_Rev) * 100, 0) AS Brand_HHI_Contribution
FROM Sales2024 s
CROSS JOIN MarketTotals m
ORDER BY s.Annual_Revenue_INR_Crores DESC;

-- ----------------------------------------------------------------------------
-- QUERY 3: Year-over-Year Brand Revenue Growth (2021-2024) using LAG()
-- KPI: Competitor Growth Trajectory
-- ----------------------------------------------------------------------------
SELECT 
    Year,
    Brand_Name,
    Annual_Revenue_INR_Crores,
    LAG(Annual_Revenue_INR_Crores, 1) OVER (PARTITION BY Brand_Name ORDER BY Year) AS Prev_Year_Rev_INR_Cr,
    ROUND(
        ((Annual_Revenue_INR_Crores - LAG(Annual_Revenue_INR_Crores, 1) OVER (PARTITION BY Brand_Name ORDER BY Year)) /
        LAG(Annual_Revenue_INR_Crores, 1) OVER (PARTITION BY Brand_Name ORDER BY Year)) * 100, 2
    ) AS YoY_Growth_Pct
FROM fact_competitor_sales
WHERE Brand_Name != 'NovaGast-CLDN (Our Asset)'
ORDER BY Brand_Name, Year ASC;

-- ----------------------------------------------------------------------------
-- QUERY 4: Regional Gastric Cancer Incidence & ASR Burden Ranking
-- KPI: Regional Distribution & Geographic Prioritization
-- ----------------------------------------------------------------------------
SELECT 
    Region,
    COUNT(State) AS Total_Registries,
    ROUND(AVG(ASR_Incidence_Male_Per_100k), 1) AS Avg_Male_ASR,
    ROUND(AVG(ASR_Incidence_Female_Per_100k), 1) AS Avg_Female_ASR,
    SUM(Estimated_Annual_Cases_2024) AS Regional_Annual_Cases,
    ROUND((SUM(Estimated_Annual_Cases_2024) * 100.0 / (SELECT SUM(Estimated_Annual_Cases_2024) FROM fact_epidemiology_regional)), 2) AS National_Share_Pct,
    ROUND(AVG(Diagnostic_Access_Score), 1) AS Avg_Diagnostic_Access_Score
FROM fact_epidemiology_regional
GROUP BY Region
ORDER BY Regional_Annual_Cases DESC;

-- ----------------------------------------------------------------------------
-- QUERY 5: Biomarker Segment Profiling (CLDN18.2 Expression x HER2 x PD-L1)
-- KPI: Target Patient Segmentation & Biomarker Prevalence
-- ----------------------------------------------------------------------------
SELECT 
    CLDN18_2_Expression,
    HER2_Status,
    PDL1_CPS_Score,
    COUNT(Patient_ID) AS Patient_Count,
    ROUND((COUNT(Patient_ID) * 100.0 / (SELECT COUNT(*) FROM fact_patient_cohorts)), 2) AS Population_Share_Pct,
    SUM(Targetable_Biomarker_Flag) AS Total_Targetable_Flagged
FROM fact_patient_cohorts
GROUP BY CLDN18_2_Expression, HER2_Status, PDL1_CPS_Score
ORDER BY Patient_Count DESC;

-- ----------------------------------------------------------------------------
-- QUERY 6: Hospital Account Prioritization & Diagnostic Capability Matrix
-- KPI: Hospital Distribution & Key Account Access
-- ----------------------------------------------------------------------------
SELECT 
    Tier,
    Hospital_Type,
    COUNT(Hospital_ID) AS Hospital_Accounts,
    SUM(Bed_Capacity) AS Total_Beds,
    SUM(Medical_Oncologists_Count) AS Total_Oncologists,
    SUM(Annual_Gastric_Cancer_Patients) AS Total_Patient_Volume,
    SUM(InHouse_IHC_Biomarker_Lab) AS Accounts_With_IHC,
    SUM(InHouse_NGS_Testing) AS Accounts_With_NGS,
    ROUND((SUM(InHouse_IHC_Biomarker_Lab) * 100.0 / COUNT(Hospital_ID)), 1) AS IHC_Diagnostic_Penetration_Pct
FROM dim_hospitals
GROUP BY Tier, Hospital_Type
ORDER BY Tier ASC, Total_Patient_Volume DESC;

-- ----------------------------------------------------------------------------
-- QUERY 7: Therapy Cost per Cycle & Annual Expenditure Differential
-- KPI: Pricing Comparison & Cost Benchmarking
-- ----------------------------------------------------------------------------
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

-- ----------------------------------------------------------------------------
-- QUERY 8: Payer Mix & Financial Burden Analysis
-- KPI: Patient Demographics & Access Barriers
-- ----------------------------------------------------------------------------
SELECT 
    Payer_Type,
    COUNT(Patient_ID) AS Patient_Count,
    ROUND((COUNT(Patient_ID) * 100.0 / (SELECT COUNT(*) FROM fact_patient_cohorts)), 2) AS Payer_Share_Pct,
    ROUND(AVG(Annual_Therapy_Spend_INR), 0) AS Avg_Annual_Spend_INR,
    ROUND(AVG(Annual_Therapy_Spend_USD), 0) AS Avg_Annual_Spend_USD,
    ROUND(AVG(Adherence_Score_Pct), 1) AS Avg_Adherence_Pct
FROM fact_patient_cohorts
GROUP BY Payer_Type
ORDER BY Patient_Count DESC;

-- ----------------------------------------------------------------------------
-- QUERY 9: Diagnostic Delay Impact on Disease Stage at Presentation
-- KPI: Patient Journey & Diagnostic Bottlenecks
-- ----------------------------------------------------------------------------
SELECT 
    Disease_Stage,
    COUNT(Patient_ID) AS Patient_Count,
    ROUND((COUNT(Patient_ID) * 100.0 / (SELECT COUNT(*) FROM fact_patient_cohorts)), 2) AS Stage_Distribution_Pct,
    ROUND(AVG(Diagnostic_Delay_Months), 1) AS Mean_Diagnostic_Delay_Months,
    MIN(Diagnostic_Delay_Months) AS Min_Delay_Months,
    MAX(Diagnostic_Delay_Months) AS Max_Delay_Months
FROM fact_patient_cohorts
GROUP BY Disease_Stage
ORDER BY Mean_Diagnostic_Delay_Months DESC;

-- ----------------------------------------------------------------------------
-- QUERY 10: Treatment Line Progression & Patient Attrition Analysis
-- KPI: Treatment Line Distribution
-- ----------------------------------------------------------------------------
SELECT 
    Treatment_Line,
    COUNT(Patient_ID) AS Patient_Count,
    ROUND((COUNT(Patient_ID) * 100.0 / (SELECT COUNT(*) FROM fact_patient_cohorts)), 2) AS Line_Share_Pct,
    ROUND(AVG(Annual_Therapy_Spend_INR), 0) AS Avg_Line_Expenditure_INR
FROM fact_patient_cohorts
GROUP BY Treatment_Line
ORDER BY Patient_Count DESC;

-- ----------------------------------------------------------------------------
-- QUERY 11: Patient Adherence Rate by Payer Type and Therapy Line
-- KPI: Treatment Adoption & Compliance
-- ----------------------------------------------------------------------------
SELECT 
    Payer_Type,
    Treatment_Line,
    COUNT(Patient_ID) AS Patient_Cohort,
    ROUND(AVG(Adherence_Score_Pct), 2) AS Mean_Adherence_Pct,
    SUM(CASE WHEN Adherence_Score_Pct >= 80.0 THEN 1 ELSE 0 END) AS High_Adherence_Patients,
    ROUND((SUM(CASE WHEN Adherence_Score_Pct >= 80.0 THEN 1 ELSE 0 END) * 100.0 / COUNT(Patient_ID)), 1) AS High_Adherence_Compliance_Pct
FROM fact_patient_cohorts
GROUP BY Payer_Type, Treatment_Line
ORDER BY Payer_Type, Treatment_Line;

-- ----------------------------------------------------------------------------
-- QUERY 12: Targeted Therapy Adoption Rate among Biomarker-Positive Cohorts
-- KPI: Treatment Adoption in HER2 / PD-L1 / CLDN18.2 Segments
-- ----------------------------------------------------------------------------
SELECT 
    Assigned_Therapy,
    HER2_Status,
    PDL1_CPS_Score,
    CLDN18_2_Expression,
    COUNT(Patient_ID) AS Prescribed_Patient_Count
FROM fact_patient_cohorts
WHERE Targetable_Biomarker_Flag = 1
GROUP BY Assigned_Therapy, HER2_Status, PDL1_CPS_Score, CLDN18_2_Expression
ORDER BY Prescribed_Patient_Count DESC;

-- ----------------------------------------------------------------------------
-- QUERY 13: Regional Healthcare Bed & Oncologist Density per 1,000 Incident Cases
-- KPI: Regional Healthcare Infrastructure Index
-- ----------------------------------------------------------------------------
WITH RegionalInfra AS (
    SELECT 
        Region,
        SUM(Bed_Capacity) AS Total_Beds,
        SUM(Medical_Oncologists_Count) AS Total_Oncologists
    FROM dim_hospitals
    GROUP BY Region
),
RegionalCases AS (
    SELECT 
        Region,
        SUM(Estimated_Annual_Cases_2024) AS Annual_Cases
    FROM fact_epidemiology_regional
    GROUP BY Region
)
SELECT 
    i.Region,
    c.Annual_Cases,
    i.Total_Beds,
    i.Total_Oncologists,
    ROUND((CAST(i.Total_Beds AS FLOAT) / c.Annual_Cases) * 1000, 1) AS Beds_Per_1k_Cases,
    ROUND((CAST(i.Total_Oncologists AS FLOAT) / c.Annual_Cases) * 1000, 2) AS Oncologists_Per_1k_Cases
FROM RegionalInfra i
JOIN RegionalCases c ON i.Region = c.Region
ORDER BY Beds_Per_1k_Cases DESC;

-- ----------------------------------------------------------------------------
-- QUERY 14: Competitor Pricing & Annual Cost Elasticity Ranking
-- KPI: Pricing Comparison & Value Proposition
-- ----------------------------------------------------------------------------
SELECT 
    Brand_Name,
    Molecule,
    Annual_Therapy_Cost_INR,
    Annual_Therapy_Cost_USD,
    DENSE_RANK() OVER (ORDER BY Annual_Therapy_Cost_INR DESC) AS Cost_Premium_Rank
FROM dim_therapies;

-- ----------------------------------------------------------------------------
-- QUERY 15: Projected Revenue Capture of Lead Targeted Asset (2025-2030)
-- KPI: Revenue Opportunity & SOM CAGR
-- ----------------------------------------------------------------------------
SELECT 
    Year,
    Our_Asset_Captured_Patients AS Annual_Patient_Volume,
    SOM_Revenue_INR_Crores AS Revenue_INR_Crores,
    SOM_Revenue_USD_Millions AS Revenue_USD_Millions,
    Our_Market_Share_In_SAM_Pct AS Market_Share_Pct
FROM fact_market_sizing_projections
WHERE Year >= 2025
ORDER BY Year ASC;
