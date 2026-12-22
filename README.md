# Hospital Service Activation and Volume Optimization

**DS321 – Linear and Integer Programming | Group 13 | Case 13**
Faculty of Computers and Artificial Intelligence, Cairo University
Course instructor: Dr. Basma Mostafa Hassan

## Overview

A community hospital is deciding which diagnostic services to run in a new wing, and at what weekly volume. The goal is to maximize total contribution after one-time opening charges.

- Services: MRI, CT, Ultrasound, X-ray, Laboratory
- Volume is measured in blocks of 20 patients
- An opened service handles 2 to 6 blocks
- At most 3 services may be opened

## Model

`xᵢ` = number of blocks (integer), `yᵢ` = 1 if service *i* is opened (binary).

```
Max Z = 16x1 + 21x2 + 35x3 + 27x4 + 17x5 - 7y1 - 11y2 - 6y3 - 7y4 - 11y5

Clinical staff     x1 + 4x2 + 7x3 + 3x4 + 2x5 <= 45
Equipment         7x1 + 4x2 +  x3 + 2x4 + 2x5 <= 56
Operating budget   x1 + 4x2 + 3x3 +  x4 + 6x5 <= 53
Maintenance       4x1 + 5x2 + 3x3 + 7x4 + 4x5 <= 61
Patient flow      4x1 +  x2 + 2x3 + 6x4 + 7x5 <= 55
Activation        2yi <= xi <= 6yi             (i = 1..5)
Open services     y1 + y2 + y3 + y4 + y5 <= 3
```

## Optimal Solution

| Service | Blocks | Patients per week |
|---|---:|---:|
| MRI | 5 | 100 |
| Ultrasound | 4 | 80 |
| X-ray | 4 | 80 |
| CT, Laboratory | Not opened | 0 |

- **Net contribution:** EGP 308 thousand
- **LP relaxation bound:** EGP 318.41 thousand
- **Integrality gap:** 3.27%

## WP5 – Simplex method in matrix form (LP relaxation)

- Report section: `report/sections/Group13_WP5_MatrixSimplex.docx`.
- TORA screenshots: `software/tora/screenshots/WP5_TORA_*.png`.
- TORA input file: `software/tora/input/WP5_case13_LP_relaxation.txt` (10 variables, 16 constraints, relaxation: 0 <= y <= 1).
- Result: Z = 318.41 (LP relaxation); optimal basis found in TORA iteration 10.


## Repository Structure

```
.
├── report/
│   ├── sections/        # One file per work package
│   └── figures/         # Graphs, trees, hand calculations
└── software/
    ├── python/          # PuLP scripts
    └── tora/
        ├── input/
        ├── output/
        └── screenshots/
```

## How to Run

```bash
pip install pulp==2.9.0
cd software/python
python wp8_case13_branch_and_bound.py
```

## Work Packages

| WP | Topic | Member | ID |
|---|---|---|---|
| 1 | Narrative analysis and data extraction | | |
| 2 | Mathematical formulation |Mina Hany Atef |20240624 |
| 3 | Graphical method | Habiba Hassan | 20242099 |
| 4 | Simplex method by hand | | |
| 5 | Simplex in matrix form | Habiba Abd Allah | 20242101 |
| 6 | Duality | Sama Nabil Abd Elsamed | 20240249 |
| 7 | Sensitivity and what-if analysis | Salma Mohamed Zakaria | 20240239 |
| 8 | Branch and bound | Nada Essam Hamed | 20242371 | 
| 9 | Software implementation and verification | | |
| 10 | Recommendation and report editing | | |
