# Goals

## Main output
A **physical device**: a circuit built and soldered by hand, with buttons and a small display, that takes simulated patient details (age, sex, weight, height, vitals) and shows a remifentanil infusion rate and offset time.

## Secondary output
A **web application** (Next.js on Vercel) of the same calculator. It doubles as the reference implementation the device is checked against, and a place to try ideas quickly.

## Qualification
Pearson Level 3 National Extended Diploma, advanced electronics. Exact unit and assessment criteria: **not yet confirmed** (see `../blockers.md`).

## Learning goal
This is a learning project. Everything built must be something Leela can explain in her own words. AI is used to speed up and support learning, not to replace understanding. See `../understanding/`.

## Success criteria (draft, to refine)
- Device output matches the web calculator within a stated tolerance across a set of seeded test patients.
- Invalid inputs are rejected and the user is told why.
- The screen always says it is for education only.
- Leela can explain every sub-system, formula and line of code, and pass quizzes on them.
- Full evidence trail: design, build, test log, evaluation.

## Hard rule
Simulated patients only. Not for clinical use. See `../research/assessment-and-safety.md`.
