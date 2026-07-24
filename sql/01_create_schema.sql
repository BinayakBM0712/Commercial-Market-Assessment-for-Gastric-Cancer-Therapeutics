-- ============================================================================
-- SQL Schema Definition DDL: Gastric Cancer Commercial Assessment (India)
-- Database Engine: SQLite / ANSI SQL Compatible
-- Design Pattern: Star-Schema (Dimension & Fact Tables)
-- Author: Senior Healthcare Analytics Consultant (IQVIA Practice Lead)
-- ============================================================================

-- Drop existing tables if re-initialising
DROP TABLE IF EXISTS fact_market_sizing_projections;
DROP TABLE IF EXISTS fact_competitor_sales;
DROP TABLE IF EXISTS fact_patient_cohorts;
DROP TABLE IF EXISTS fact_epidemiology_regional;
DROP TABLE IF EXISTS dim_hospitals;
DROP TABLE IF EXISTS dim_therapies;
DROP TABLE IF EXISTS dim_demographics;

-- ----------------------------------------------------------------------------
-- 1. DIMENSION TABLE: Demographics & Payer Profiles
-- ----------------------------------------------------------------------------
CREATE TABLE dim_demographics (
    Patient_ID VARCHAR(30) PRIMARY KEY,
    Gender VARCHAR(10) NOT NULL CHECK (Gender IN ('Male', 'Female')),
    Age INTEGER NOT NULL CHECK (Age BETWEEN 0 AND 120),
    Region VARCHAR(30) NOT NULL,
    Payer_Type VARCHAR(50) NOT NULL
);

-- ----------------------------------------------------------------------------
-- 2. DIMENSION TABLE: Therapeutics & Pricing Master
-- ----------------------------------------------------------------------------
CREATE TABLE dim_therapies (
    Brand_Name VARCHAR(100) PRIMARY KEY,
    Molecule VARCHAR(100) NOT NULL,
    Manufacturer VARCHAR(100) NOT NULL,
    Launch_Year_India INTEGER,
    Line_Of_Therapy VARCHAR(50) NOT NULL,
    Biomarker_Target VARCHAR(100),
    List_Price_INR_Per_Cycle DECIMAL(12,2) NOT NULL,
    List_Price_USD_Per_Cycle DECIMAL(10,2) NOT NULL,
    Cycles_Per_Year INTEGER NOT NULL,
    Annual_Therapy_Cost_INR DECIMAL(14,2) NOT NULL,
    Annual_Therapy_Cost_USD DECIMAL(12,2) NOT NULL,
    Patent_Status VARCHAR(50) NOT NULL,
    Is_Biosimilar TINYINT CHECK (Is_Biosimilar IN (0, 1))
);

-- ----------------------------------------------------------------------------
-- 3. DIMENSION TABLE: Healthcare Infrastructure & Hospital Tiers
-- ----------------------------------------------------------------------------
CREATE TABLE dim_hospitals (
    Hospital_ID VARCHAR(30) PRIMARY KEY,
    Hospital_Name VARCHAR(150) NOT NULL,
    Region VARCHAR(30) NOT NULL,
    Hospital_Type VARCHAR(80) NOT NULL,
    Tier VARCHAR(30) NOT NULL,
    Bed_Capacity INTEGER NOT NULL,
    Medical_Oncologists_Count INTEGER NOT NULL,
    Annual_Gastric_Cancer_Patients INTEGER NOT NULL,
    CGHS_Empanelled TINYINT CHECK (CGHS_Empanelled IN (0, 1)),
    PMJAY_Empanelled TINYINT CHECK (PMJAY_Empanelled IN (0, 1)),
    InHouse_IHC_Biomarker_Lab TINYINT CHECK (InHouse_IHC_Biomarker_Lab IN (0, 1)),
    InHouse_NGS_Testing TINYINT CHECK (InHouse_NGS_Testing IN (0, 1)),
    Avg_Monthly_Oncology_Bed_Occupancy_Pct DECIMAL(5,2)
);

-- ----------------------------------------------------------------------------
-- 4. FACT TABLE: Regional Epidemiology & Registries (ICMR-NCDIR)
-- ----------------------------------------------------------------------------
CREATE TABLE fact_epidemiology_regional (
    Region VARCHAR(30) NOT NULL,
    State VARCHAR(50) NOT NULL,
    Registry_Location VARCHAR(100) NOT NULL,
    ASR_Incidence_Male_Per_100k DECIMAL(5,2) NOT NULL,
    ASR_Incidence_Female_Per_100k DECIMAL(5,2) NOT NULL,
    Estimated_Annual_Cases_2024 INTEGER NOT NULL,
    Diagnostic_Access_Score DECIMAL(3,1) NOT NULL,
    Regional_Share_Of_National_Cases_Pct DECIMAL(5,2)
);

-- ----------------------------------------------------------------------------
-- 5. FACT TABLE: Patient Cohorts & Biomarker Expressions
-- ----------------------------------------------------------------------------
CREATE TABLE fact_patient_cohorts (
    Patient_ID VARCHAR(30) PRIMARY KEY,
    Region VARCHAR(30) NOT NULL,
    Gender VARCHAR(10) NOT NULL,
    Age INTEGER NOT NULL,
    Disease_Stage VARCHAR(30) NOT NULL,
    HER2_Status VARCHAR(20) NOT NULL,
    PDL1_CPS_Score VARCHAR(20) NOT NULL,
    CLDN18_2_Expression VARCHAR(30) NOT NULL,
    Diagnostic_Delay_Months DECIMAL(4,1),
    Payer_Type VARCHAR(50) NOT NULL,
    Treatment_Line VARCHAR(50) NOT NULL,
    Assigned_Therapy VARCHAR(100) NOT NULL,
    Annual_Therapy_Spend_INR DECIMAL(14,2) NOT NULL,
    Annual_Therapy_Spend_USD DECIMAL(12,2) NOT NULL,
    Adherence_Score_Pct DECIMAL(5,2),
    Targetable_Biomarker_Flag TINYINT CHECK (Targetable_Biomarker_Flag IN (0, 1)),
    FOREIGN KEY (Patient_ID) REFERENCES dim_demographics(Patient_ID),
    FOREIGN KEY (Assigned_Therapy) REFERENCES dim_therapies(Brand_Name)
);

-- ----------------------------------------------------------------------------
-- 6. FACT TABLE: Competitor Brand Sales Performance (2021-2024)
-- ----------------------------------------------------------------------------
CREATE TABLE fact_competitor_sales (
    Year INTEGER NOT NULL,
    Brand_Name VARCHAR(100) NOT NULL,
    Molecule VARCHAR(100) NOT NULL,
    Manufacturer VARCHAR(100) NOT NULL,
    Annual_Revenue_INR_Crores DECIMAL(12,2) NOT NULL,
    Annual_Revenue_USD_Millions DECIMAL(10,2) NOT NULL,
    Treated_Patient_Volume INTEGER NOT NULL,
    PRIMARY KEY (Year, Brand_Name),
    FOREIGN KEY (Brand_Name) REFERENCES dim_therapies(Brand_Name)
);

-- ----------------------------------------------------------------------------
-- 7. FACT TABLE: Market Sizing Projections (TAM / SAM / SOM 2024-2030)
-- ----------------------------------------------------------------------------
CREATE TABLE fact_market_sizing_projections (
    Year INTEGER PRIMARY KEY,
    Incident_Patients_TAM_Volume INTEGER NOT NULL,
    Diagnosed_Patients_Volume INTEGER NOT NULL,
    Advanced_Stage_Patients_Volume INTEGER NOT NULL,
    Medically_Fit_1L_SAM_Volume INTEGER NOT NULL,
    Targetable_Biomarker_SOM_Volume INTEGER NOT NULL,
    Our_Asset_Captured_Patients INTEGER NOT NULL,
    TAM_INR_Crores DECIMAL(12,2) NOT NULL,
    TAM_USD_Millions DECIMAL(10,2) NOT NULL,
    SAM_INR_Crores DECIMAL(12,2) NOT NULL,
    SAM_USD_Millions DECIMAL(10,2) NOT NULL,
    SOM_Revenue_INR_Crores DECIMAL(12,2) NOT NULL,
    SOM_Revenue_USD_Millions DECIMAL(10,2) NOT NULL,
    Our_Market_Share_In_SAM_Pct DECIMAL(5,2) NOT NULL
);

-- Indexing for high-performance analytical queries
CREATE INDEX idx_pt_region ON fact_patient_cohorts(Region);
CREATE INDEX idx_pt_stage ON fact_patient_cohorts(Disease_Stage);
CREATE INDEX idx_pt_therapy ON fact_patient_cohorts(Assigned_Therapy);
CREATE INDEX idx_sales_year ON fact_competitor_sales(Year);
