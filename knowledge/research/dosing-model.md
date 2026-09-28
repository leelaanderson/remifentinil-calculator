# Dosing model (Minto)

Source: Minto et al., Anesthesiology 1997;86:10-23. **Coefficients here come from a secondary teaching PDF (Galeno, Univ. of Porto) and still need checking against the original paper.** Interactive version: `docs/remifentanil-device-research.pdf` (snapshot) and the web app when built.

## Formulas
```
LBM male   = 1.10*W - 128*(W/H)^2      (W kg, H cm)
LBM female = 1.07*W - 148*(W/H)^2
V1  = 5.1  - 0.0201*(age-40) + 0.072*(LBM-55)
V2  = 9.82 - 0.0811*(age-40) + 0.108*(LBM-55)
V3  = 5.42
CL1 = 2.6  - 0.0162*(age-40) + 0.0191*(LBM-55)
CL2 = 2.05 - 0.0301*(age-40)
CL3 = 0.076 - 0.00113*(age-40)
ke0 = 0.595 - 0.007*(age-40)
k10=CL1/V1  k12=CL2/V1  k13=CL3/V1  k21=CL2/V2  k31=CL3/V3
dA1/dt = u - (k10+k12+k13)A1 + k21*A2 + k31*A3
dA2/dt = k12*A1 - k21*A2
dA3/dt = k13*A1 - k31*A3
dCe/dt = ke0*(C1 - Ce),   C1 = A1/V1
```

## Worked check
Male, 40 y, 70 kg, 175 cm: LBM 56.52, V1 5.21, CL1 2.63. At 0.1 mcg/kg/min (7 mcg/min) steady state = 7/2.63 = 2.66 ng/mL, matching the label rule of about 2.5 ng/mL per 0.1 mcg/kg/min. Same body at 75 y gives 3.39 ng/mL (about 27% higher).

## Key facts
- Context-sensitive half-time about 3 to 4 minutes, roughly independent of infusion length.
- Effect-site half-life = ln2/ke0: about 1.2 min at 40 y, about 2 min at 75 y.
- Label: halve the starting dose over 65 (from search snippets, verify).
- James formula fails at very high BMI: cap BMI (we use 35) or use another LBM formula.
- Educational vitals rule used in the simulator (arbitrary thresholds): RR<8 or SpO2<92 stop; HR<50 or SBP<90 reduce 25%; borderline vitals hold; else OK.

## Uncertain
Bolus range about 0.5-1 mcg/kg, infusion 0.05-0.5 mcg/kg/min, wake-up level about 1-2 ng/mL: all from snippets or recall. Verify against the drug label.
