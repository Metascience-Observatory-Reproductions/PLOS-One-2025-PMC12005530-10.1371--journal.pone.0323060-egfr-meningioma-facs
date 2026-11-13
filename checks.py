"""Consistency checks on S3 File of PMC12005530 that need no random-number generator.

Needs only the standard library. Reads s3_file.csv (the workbook's data cells) and
s3_summary_cells.csv (the workbook's mean / SD formula cells with their stored values).
Run:  python checks.py
"""
import csv
import math
import re
import statistics as st
import zipfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "s3_file.csv", encoding="utf-8")))
E = "FACS EGFR VIII POSITIVE CELLS: Percentage of MFI (Mean fluoresence intensity) (column E)"
H, J, D = "MG Grade I (column H)", "MG Grade II (column J)", "Grade (column D, no header)"
by_row = {int(r["sheet_row"]): r for r in rows}
e1 = [float(by_row[r][E]) for r in range(4, 38)]      # the Grade I list (column H has these 34 rows)
e2 = [float(by_row[r][E]) for r in range(38, 60)]     # Grade II list (column J has these 22 rows)
summary = {r["cell"]: float(r["cached_value"]) for r in csv.DictReader(open(HERE / "s3_summary_cells.csv"))}
fmt = lambda x, n=6: f"{x:.{n}f}"
pop_sd = lambda v: st.pstdev(v)

print("1. Copies inside the sheet")
same_h = sum(by_row[r][E] == by_row[r][H] for r in range(4, 38))
same_j = sum(by_row[r + 34][E] == by_row[r][J] for r in range(4, 26))
print(f"   column H equals column E on rows 4-37 (as written): {same_h} of 34; "
      f"column J equals E38:E59: {same_j} of 22")

print("2. Grade I list (E4:E37, n = 34)")
m1, s1, p1 = st.mean(e1), st.stdev(e1), pop_sd(e1)
print(f"   mean {fmt(m1, 9)}; sample SD {fmt(s1)}; population SD {fmt(p1)}")
print(f"   mean minus 28.1671 = {m1 - 28.1671:+.2e}")
incl = st.stdev(e1 + [m1])
print(f"   SD of the 34 values plus their mean (the range of the sheet's =STDEV(H4:H38), which contains the "
      f"mean cell H38): {fmt(incl)}; the sheet's stored value is {fmt(summary['H39'])}")
print(f"   paper Table 4: mean 28.17%, SD 8.38%.  SPSS output (S1 File): mean 28.16706%, SD 8.383717%.")
print(f"   so 8.38 is the population SD (or the SD including the mean cell); the sample SD of the values is {fmt(s1, 4)}")

print("3. Grade II list (E38:E59, n = 22)")
m2, s2 = st.mean(e2), st.stdev(e2)
print(f"   mean {fmt(m2)}; sample SD {fmt(s2)}; the sheet's stored cells: mean {fmt(summary['J26'])}, SD {fmt(summary['J27'])}")
print(f"   paper Table 4: mean 12.89%, SD 4.34%.  SPSS output (S1 File): mean 12.89091%, SD 4.341594%.")
need = 22 * 12.89091 - sum(e2[1:])
alt = [need] + e2[1:]
print(f"   the mean would be 12.89091 if E38 were {fmt(need, 4)} instead of {e2[0]}; the sample SD would then be {fmt(st.stdev(alt), 4)}")

print("4. Values quoted from Fig 5 (original caption 25.8% and 11.1%; corrected caption 25.88% and 11.3%)")
print(f"   E15 (S.No 12) = {by_row[15][E]} -> rounds to {round(float(by_row[15][E]), 2):.2f}; E38 (S.No 35) = {by_row[38][E]}")
dec = Counter(len(v.split(".")[1]) if "." in v else 0 for v in (by_row[r][E] for r in range(4, 60)))
print(f"   decimal places of the 56 values in column E: {dict(sorted(dec.items()))}")
odd = [(r, by_row[r][E]) for r in range(4, 60) if len(by_row[r][E].split(".")[1]) not in (7, 8)]
print(f"   values not printed with 7 or 8 decimals: {odd}")

print("5. Grade labels")
lab = Counter(by_row[r][D] for r in range(4, 60))
print(f"   column D labels (S.No 1-56): {dict(lab)}; the first 'II' is on sheet row "
      f"{min(r for r in range(4, 60) if by_row[r][D] == 'II')} (S.No {by_row[min(r for r in range(4, 60) if by_row[r][D] == 'II')]['S.No']}), "
      f"while column H lists 34 values for Grade I (S.No 1-34) and the paper reports n = 34 and n = 22")

print("6. Ages (column B)")
ages = [int(by_row[r]["Age"]) for r in range(4, 60)]
print(f"   S3 File: n {len(ages)}; mean {st.mean(ages):.2f}, SD {st.stdev(ages):.3f}, range {min(ages)}-{max(ages)}; "
      f"under 50: {sum(a < 50 for a in ages)}; 50 or over: {sum(a >= 50 for a in ages)}")
print("   S1 File (SPSS output): Age mean 44.59, SD 12.232, minimum 22, maximum 65; the original article's "
      "Table 1 prints '< 50 35' and '≤ 50 21'")
print(f"   sex: {dict(Counter(by_row[r]['Gender'] for r in range(4, 60)))}")

print("7. All 56 FACS values (E4:E59) against the SPSS output in S1 File")
allv = e1 + e2
q = st.quantiles(allv, n=4, method="inclusive")
print(f"   S3 File: mean {fmt(st.mean(allv), 5)}, SD {fmt(st.stdev(allv), 5)}, min {min(allv)}, max {max(allv)}, "
      f"quartiles {q[0]:.2f} / {q[1]:.2f} / {q[2]:.2f}")
print("   S1 File: mean 22.16571, SD 10.297690, min 2.700, max 50.500, quartiles 14.60 / 20.55 / 26.70")

print("8. Workbook properties (if sources/pone.0323060.s003.xlsx has been downloaded)")
x = HERE / "sources" / "pone.0323060.s003.xlsx"
if x.exists():
    core = zipfile.ZipFile(x).read("docProps/core.xml").decode("utf-8")
    pick = lambda t: (re.search(rf"<{t}[^>]*>([^<]*)</{t}>", core) or [None, "?"])[1]
    print(f"   created {pick('dcterms:created')}, modified {pick('dcterms:modified')}; "
          f"these are file properties and do not show when the values were produced")
else:
    print("   not available (sources/ is not committed)")
