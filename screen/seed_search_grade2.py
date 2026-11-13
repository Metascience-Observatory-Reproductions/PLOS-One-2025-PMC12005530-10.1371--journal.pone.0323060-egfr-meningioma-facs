"""Search NumPy's legacy normal stream for the 21 Grade II values E39:E59 of S3 File.

For every seed 0..299999 and start position 0, 1, 2 it takes 21 standard-normal draws and
computes the absolute Pearson correlation with the published values. A value that was
generated as mean + sd * draw (any mean, any sd) would give a correlation of 1.0000000.
Needs only numpy.   Run from the repo folder:  python screen/seed_search_grade2.py
"""
import csv
import numpy as np

rows = list(csv.DictReader(open("s3_file.csv", encoding="utf-8")))
col = "FACS EGFR VIII POSITIVE CELLS: Percentage of MFI (Mean fluoresence intensity) (column E)"
y = np.array([float(r[col]) for r in rows if 39 <= int(r["sheet_row"]) <= 59])   # S.No 36-56
assert len(y) == 21
yc = (y - y.mean()) / np.linalg.norm(y - y.mean())
best = (0.0, None)
for seed in range(300000):
    z = np.random.RandomState(seed).standard_normal(23)
    for off in (0, 1, 2):
        x = z[off:off + 21] - z[off:off + 21].mean()
        c = abs(x @ yc) / np.linalg.norm(x)
        if c > best[0]:
            best = (c, (seed, off))
print(f"best |correlation| over 300000 seeds x 3 positions: {best[0]:.4f} (seed {best[1][0]}, position {best[1][1]})")
print("a column generated as mean + sd * draw would give 1.0000")
