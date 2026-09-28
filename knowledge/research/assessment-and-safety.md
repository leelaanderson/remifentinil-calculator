# Assessment framing and safety

Research was for UK A-level generally. **Nothing here is specific to the Pearson Level 3 National Extended Diploma yet.** Confirm the unit brief and grading criteria.

## Evidence pattern that suits most courses
Analysis and requirements -> design (block diagram, schematic, calculations) -> build log -> testing against measurable criteria -> evaluation with third-party feedback.

## Requirements
Make each measurable and traceable to a test ID, e.g. "device dose within 1% of reference for all 100 seeded patients". Include an intended-purpose statement.

## Testing
Independent reference (spreadsheet or Python), boundary and invalid inputs, seeded synthetic cohort with mean and max error, alarm tests, sanity check of offset half-time about 3-4 min, test log that keeps failures and fixes, traceability matrix.

## Safety and regulation
- Educational only. Synthetic data only. Label screen and case.
- Never silently clamp values: tell the user.
- In the UK, software that calculates a dose for a real patient can be a medical device (MHRA), needing registration and UKCA/CE marking. This project avoids that by being non-clinical. Explain it in the write-up. Check current MHRA position.
- Mention ISO 14971 (risk management) and IEC 62304 (software lifecycle) as what a real product would need.
- Power: USB 5 V, no mains. Protected charger for any LiPo. Risk assessment for soldering, batteries, 3D printing.

## Stretch ideas
Offset curve on the OLED, buzzer/LED alarm, data logging, model selector (Minto vs Eleveld), sensitivity analysis, Wi-Fi dashboard.

Sources: MHRA stand-alone software guidance (gov.uk); ukesf.org EPQ guide; greenlight.guru ISO 14971 and IEC 62304 overviews.
