# Software files

## Python

- `python/wp8_case13_branch_and_bound.py` - solves the LP relaxation, the supplied branch-and-bound nodes, and the final integer model.
- `../requirements.txt` - pins PuLP to version 2.9.0.

From the repository root, install the dependency and run the script:

```powershell
py -m pip install -r requirements.txt
py software/python/wp8_case13_branch_and_bound.py
```

## TORA

- `tora/input/Case13_TORA_Input_Matrix_Reference.csv` - manual-entry model matrix.
- `tora/input/TORA_Run_Guide_Case13.txt` - instructions for entering and solving the model in TORA.
- `tora/output/Case13_TORA_BB_Report.pdf` - TORA branch-and-bound report.
- `tora/screenshots/` - TORA run screenshots.

`WP8_TORA_Evidence.pdf` is in `report/sections/`. The supplied submission ZIP did not include the DOCX evidence file mentioned in its README.
