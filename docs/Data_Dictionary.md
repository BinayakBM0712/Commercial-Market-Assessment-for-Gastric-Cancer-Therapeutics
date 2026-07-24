# Data Dictionary & Metadata Reference

**Repository**: Commercial Market Assessment for Gastric Cancer Therapeutics (India Market)  
**Database**: `data/processed/gastric_cancer_commercial.db`  

---

## 1. Table: `dim_demographics`
| Column Name | Data Type | Primary Key | Description | Example Values |
| :--- | :--- | :--- | :--- | :--- |
| `Patient_ID` | VARCHAR(30) | Yes | Unique identifier for patient cohort record. | `PT_IN_000001` |
| `Gender` | VARCHAR(10) | No | Patient gender ('Male', 'Female'). | `Male` |
| `Age` | INTEGER | No | Patient age at diagnosis in years. | `58` |
| `Region` | VARCHAR(30) | No | Indian geographical region. | `South`, `Northeast` |
| `Payer_Type` | VARCHAR(50) | No | Insurance / reimbursement category. | `Out-of-Pocket / Self-Pay`, `PMJAY Ayushman Bharat` |

---

## 2. Table: `dim_therapies`
| Column Name | Data Type | Primary Key | Description | Example Values |
| :--- | :--- | :--- | :--- | :--- |
| `Brand_Name` | VARCHAR(100) | Yes | Commercial trade brand name. | `Keytruda`, `Herceptin / Ogivri` |
| `Molecule` | VARCHAR(100) | No | Active pharmaceutical ingredient (API). | `Pembrolizumab`, `Trastuzumab` |
| `Manufacturer` | VARCHAR(100) | No | Pharmaceutical manufacturer. | `MSD`, `Roche / Biocon` |
| `Launch_Year_India` | INTEGER | No | Year introduced in Indian market. | `2018` |
| `Line_Of_Therapy` | VARCHAR(50) | No | Indicated treatment line. | `1L / 2L IO`, `1L HER2+` |
| `Biomarker_Target` | VARCHAR(100) | No | Targeted molecular biomarker. | `PD-L1 CPS >= 5`, `HER2 Positive` |
| `List_Price_INR_Per_Cycle` | DECIMAL(12,2) | No | List price per cycle in INR. | `210000.00` |
| `List_Price_USD_Per_Cycle` | DECIMAL(10,2) | No | List price per cycle in USD. | `2514.97` |
| `Cycles_Per_Year` | INTEGER | No | Standard annual cycle count. | `12` |
| `Annual_Therapy_Cost_INR` | DECIMAL(14,2) | No | Total annual therapy list cost in INR. | `2520000.00` |
| `Annual_Therapy_Cost_USD` | DECIMAL(12,2) | No | Total annual therapy list cost in USD. | `30179.64` |
| `Patent_Status` | VARCHAR(50) | No | Patent exclusivity status. | `Patented`, `Off-Patent / Biosimilar` |

---

## 3. Table: `dim_hospitals`
| Column Name | Data Type | Primary Key | Description | Example Values |
| :--- | :--- | :--- | :--- | :--- |
| `Hospital_ID` | VARCHAR(30) | Yes | Unique hospital account code. | `HOSP_IN_1001` |
| `Hospital_Name` | VARCHAR(150) | No | Name of hospital medical center. | `South Regional Medical Hub 1` |
| `Region` | VARCHAR(30) | No | Indian region location. | `South` |
| `Hospital_Type` | VARCHAR(80) | No | Clinical facility classification. | `Comprehensive Cancer Center (CCC)` |
| `Tier` | VARCHAR(30) | No | Market access hospital tier. | `Tier 1 Metro`, `Tier 2 Regional` |
| `Bed_Capacity` | INTEGER | No | Total inpatient hospital beds. | `650` |
| `Medical_Oncologists_Count`| INTEGER | No | Number of medical oncologists. | `24` |
| `Annual_Gastric_Cancer_Patients`| INTEGER | No | Annual gastric cancer patient volume. | `450` |
| `CGHS_Empanelled` | TINYINT | No | Central Govt scheme empanellment (1=Yes, 0=No). | `1` |
| `PMJAY_Empanelled` | TINYINT | No | Ayushman Bharat empanellment flag. | `1` |
| `InHouse_IHC_Biomarker_Lab`| TINYINT | No | In-house IHC laboratory flag. | `1` |

---

## 4. Table: `fact_epidemiology_regional`
| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| `Region` | VARCHAR(30) | Geographic region in India. |
| `State` | VARCHAR(50) | Indian state name. |
| `Registry_Location` | VARCHAR(100) | ICMR-NCDIR PBCR registry site. |
| `ASR_Incidence_Male_Per_100k` | DECIMAL(5,2) | Age-Standardized Rate per 100k males. |
| `ASR_Incidence_Female_Per_100k` | DECIMAL(5,2) | Age-Standardized Rate per 100k females. |
| `Estimated_Annual_Cases_2024` | INTEGER | Estimated 2024 incident cases. |
| `Diagnostic_Access_Score` | DECIMAL(3,1) | Diagnostic infrastructure score (1-10). |

---

## 5. Table: `fact_market_sizing_projections`
| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| `Year` | INTEGER | Projection year (2024–2030). |
| `Incident_Patients_TAM_Volume` | INTEGER | National incident population (TAM volume). |
| `Diagnosed_Patients_Volume` | INTEGER | Diagnosed gastric cancer population. |
| `Advanced_Stage_Patients_Volume`| INTEGER | Stage III & IV metastatic patient count. |
| `Medically_Fit_1L_SAM_Volume` | INTEGER | Systemic fit 1L population (SAM volume). |
| `Targetable_Biomarker_SOM_Volume`| INTEGER | CLDN18.2 positive addressable population. |
| `Our_Asset_Captured_Patients` | INTEGER | Projected patient capture volume. |
| `TAM_INR_Crores` | DECIMAL(12,2) | Total Addressable Market value (INR Cr). |
| `SAM_INR_Crores` | DECIMAL(12,2) | Serviceable Available Market value (INR Cr). |
| `SOM_Revenue_INR_Crores` | DECIMAL(12,2) | Forecasted revenue capture (INR Cr). |
| `Our_Market_Share_In_SAM_Pct` | DECIMAL(5,2) | Lead asset market share in SAM (%). |
