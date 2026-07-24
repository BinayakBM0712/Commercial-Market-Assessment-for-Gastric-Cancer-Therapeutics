# Methodology & Analytical Assumptions Document

**Project**: Commercial Market Assessment for Gastric Cancer Therapeutics (India Market)  
**Author**: IQVIA Commercial Analytics Practice  
**Date**: July 2026  

---

## 1. Epidemiological Grounding & Data Sources
Epidemiological incidence and prevalence estimates are anchored in public global and national oncology registries:
1. **GLOBOCAN 2022 / 2024 (International Agency for Research on Cancer / WHO)**:
   - India Gastric Cancer 2024 Incidence Baseline: **73,000 cases**.
   - 5-Year Prevalence Baseline: **124,100 cases**.
   - Annual Mortality Baseline: **62,780 cases**.
   - Annual Epidemiological Growth Rate: **2.8% p.a.**
2. **ICMR-NCDIR Population-Based Cancer Registries (PBCR) India**:
   - Age-Standardized Rate (ASR) per 100,000 for males ranges from 5.1 (National Average) to **48.2 in Aizawl, Mizoram**.
   - Male-to-Female incidence ratio fixed at **2.03:1**.

---

## 2. Market Sizing Conversion Cascade Equations

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      MARKET SIZING CASCADE EQUATIONS                        │
├─────────────────────────────────────────────────────────────────────────────┤
│  TAM Volume (Cases) = National Incident Cases(t)                            │
│  Diagnosed Volume    = TAM Volume * Diagnostic_Rate(t)                      │
│  Advanced Stage Vol  = Diagnosed Volume * 0.765                             │
│  SAM Volume (Cases)  = Advanced Stage Vol * 0.820 (Medically Fit 1L)        │
│  SOM Target Pool     = SAM Volume * 0.460 (CLDN18.2 High/Moderate)          │
│  Accessible SOM Vol  = SOM Target Pool * 0.550 (Tier 1/2 Hospitals)         │
│  Captured SOM Vol    = Accessible SOM Vol * Peak Market Share(t)            │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Financial & Pricing Assumptions
- **USD / INR Foreign Exchange Baseline**: 1 USD = **83.50 INR**.
- **Lead Asset List Price (NovaGast-CLDN)**: ₹1,60,000 per cycle (~$1,916 USD).
- **Annual Treatment Duration**: 12 cycles/year (Total Annual Cost = ₹19.2 Lakhs / $23,000 USD).
- **Patient Assistance Program (PAP) Discount**: 33.3% effective discount via "Buy 2 Get 1 Free" scheme for cash-paying out-of-pocket patients.
- **CAGR Equation**:
  $$\text{CAGR} = \left( \frac{\text{Value}_{t_n}}{\text{Value}_{t_0}} \right)^{\frac{1}{n}} - 1$$
