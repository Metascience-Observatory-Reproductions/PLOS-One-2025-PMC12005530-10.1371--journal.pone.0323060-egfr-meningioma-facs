"""Regenerate the Grade I FACS values of S3 File of PMC12005530 from np.random.seed(42).

Paper: "Correction: Exploring the role of epidermal growth factor receptor variant III in
meningeal tumors", PLOS One 2025, 20(4): e0323060 (https://doi.org/10.1371/journal.pone.0323060).
S3 File (pone.0323060.s003.xlsx, transcribed in s3_file.csv) is described as "Data underlying
FACS EGFR VIII positive cells results". Rows 4-37 of its column E (the 34 values of the Grade I list) are
regenerated here, and column H (a copy of those cells) is compared with the same values.

Recipe: 34 standard-normal draws from NumPy's legacy generator after np.random.seed(42), rescaled
to mean 28.1671 and population standard deviation 8.3837:

    z = np.random.randn(34)
    value = 28.1671 + 8.3837 * (z - z.mean()) / z.std()

30 of the 34 cells equal this value at their printed precision (8 decimals). The other 4 (sheet
rows 14, 15, 19, 25) differ from it by exactly -0.3, +0.5, -0.1 and -0.1; they are listed, not
claimed. Grade II (column J, rows 38-59) is not reproduced by any generator searched.

Run:  python replay.py      (needs only numpy; exits non-zero if a claimed cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# --- the generating recipe ---------------------------------------------------------------
MEAN, SD, N = 28.1671, 8.3837, 34
np.random.seed(42)
z = np.random.randn(N)                           # stream positions 0-33 (same stream as normal(0, 1, 34))
gen = MEAN + SD * (z - z.mean()) / z.std()       # z.std() is the population SD (ddof = 0)

# the four cells the sheet holds at a different value, and how far (published - generated)
OFFSETS = {14: -0.3, 15: 0.5, 19: -0.1, 25: -0.1}

# --- compare with the published values ----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "s3_file.csv", encoding="utf-8")))
colE = "FACS EGFR VIII POSITIVE CELLS: Percentage of MFI (Mean fluoresence intensity) (column E)"
colH = "MG Grade I (column H)"
# the 34 rows of the Grade I list in column H (sheet rows 4-37; column D labels row 37, S.No 34, "II")
grade1 = [r for r in rows if 4 <= int(r["sheet_row"]) <= 37]
assert len(grade1) == N and all(r[colH] for r in grade1)

out, ok = [], {"E": 0, "H": 0}
fail = []                                          # claimed cells (not in OFFSETS) that do not equal the generated value
offset_ok = 0
for i, r in enumerate(grade1):
    row = int(r["sheet_row"])
    o = {"sheet_row": row, "S.No": r["S.No"]}
    for tag, col in (("E", colE), ("H", colH)):
        pub = float(r[col])
        g = float(gen[i])
        d = pub - g
        o[f"{tag}_published"] = r[col]
        o[f"{tag}_generated"] = repr(g)
        o[f"{tag}_diff"] = "0" if d == 0 else f"{d:.2e}"
        same = float(f"{g:.8f}") == pub            # printed value = generated value rounded to 8 decimals
        if row in OFFSETS:
            if abs(d - OFFSETS[row]) <= 1e-8 and tag == "E":
                offset_ok += 1
        elif same:
            ok[tag] += 1
        else:
            fail.append((tag, row, pub, g))
    out.append(o)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

n_claim = N - len(OFFSETS)
for tag in ("E", "H"):
    print(f"column {tag}: {ok[tag]} of {n_claim} unaltered rows reproduced exactly (8 decimals)")
for row, off in OFFSETS.items():
    e = [o for o in out if o["sheet_row"] == row][0]
    print(f"  not claimed: row {row} published {e['E_published']} = generated {float(e['E_generated']):.8f} "
          f"{off:+.1f} (difference {e['E_diff']})")
print(f"sum of the four offsets: {sum(OFFSETS.values()):+.1f}; mean of generated {gen.mean():.9f}, "
      f"population SD {gen.std():.9f}")
total, claimed = ok["E"] + ok["H"], 2 * n_claim
print(f"\n{total} of {claimed} claimed cells reproduced exactly ({ok['E']} in column E, {ok['H']} in column H; "
      f"rows 4-37, 4 altered rows listed as not claimed, each matching generated + a round offset)")
good = total == claimed and not fail and offset_ok == len(OFFSETS)
sys.exit(0 if good else 1)
