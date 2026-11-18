# Reproducing data in "Correction: Exploring the role of epidermal growth factor receptor variant III in meningeal tumors" with a random number generator

**Summary**

- **60 cells reproduced exactly.** The Grade I list of FACS percentages in S3 File (column E, rows 4-37, and its copy in column H) is 34 values. 30 of them, in each column, equal NumPy's `np.random.seed(42)` normal draws rescaled to mean 28.1671 and standard deviation 8.3837, at the 8 decimals printed.
- **What the paper says they are.** S3 File is listed as "Data underlying FACS EGFR VIII positive cells results", and the original article reports flow cytometry percentages from 34 Grade I patients. Neither text mentions simulation.
- **4 cells differ from the generated value by round amounts:** -0.3, +0.5, -0.1 and -0.1 (sum 0, so the mean is unchanged). One of them, E15, is the 25.88% shown in the corrected Fig 5.
- **Not reproduced:** the 22 Grade II values (E38:E59); no generator searched gives them.
- **The 28.1671 and 8.3837 used as targets** are the S1 File SPSS output (28.16706 and 8.383717) rounded to 4 decimals. The sample SD of the sheet's values is 8.5099, not the 8.38 the paper reports.

## Paper

Rana R., Rathi V., Chauhan K., Jain K., Chhabra S. S., Acharya R., Kalra S. K., Gupta A., Jain S., Ganguly N. K., Yadav D. K. "Correction: Exploring the role of epidermal growth factor receptor variant III in meningeal tumors." *PLOS One* 2025; 20(4): e0323060, published 17 April 2025. [doi:10.1371/journal.pone.0323060](https://doi.org/10.1371/journal.pone.0323060) · [Europe PMC](https://europepmc.org/article/PMC/PMC12005530).

The notice corrects Rana et al., *PLOS One* 2021; 16(9): e0255133 ([PMC8478197](https://europepmc.org/article/PMC/PMC8478197)), which is the source of the original-article quotations below ("original article").

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The notice says the Fig 5 Grade II control panel "is incorrect", that the results in the Fig 5 Grade I anti-EGFR vIII panel "were rounded incorrectly", and that the authors "have provided an updated Fig 5 presenting the correct Grade II Control panel, and the original data underlying the published results (S1-S4 Files)". Its S3 File is titled "Data underlying FACS EGFR VIII positive cells results" (`pone.0323060.s003.xlsx`, one sheet).

In the original article, the Methods say "Data were acquired in a conventional flow cytometer (FACS Aria III BD Biosciences, San Jose, CA)", and the Results say "The study for the detection of EGFR vIII included Grade I (n = 34) and Grade II (n = 22) meningioma patients". Its Table 4 ("Expression of FACS EGFR VIII positive cells (%) in meningioma grade I and II patients") gives mean and SD: 28.17% and 8.38% (Grade I), 12.89% and 4.34% (Grade II). Its Data Availability statement reads "All relevant data are within the manuscript and its Supporting information files."

The sheet has one row per patient (S.No 1-56, age, sex, grade label) with the percentage in column E, then column H (a copy of the first 34 values, headed "MG Grade I") and column J (a copy of the last 22, headed "MG Grade II"). `s3_file.csv` transcribes all data cells; `s3_summary_cells.csv` has the sheet's own mean and SD formula cells.

## Finding

```python
import numpy as np

np.random.seed(42)
z = np.random.randn(34)                                   # draws 0-33
grade1 = 28.1671 + 8.3837 * (z - z.mean()) / z.std()      # population SD; rows 4-37 of column E
```

- **Rows 4-37:** 30 of 34 cells equal `grade1` rounded to 8 decimals, in sheet order, in column E and again in column H (60 cells). Differences are at most 5e-9, half the last printed digit.
- **The mean and SD are not free.** The 34 generated values have mean 28.1671 and population SD 8.3837 by construction. They equal the S1 File SPSS figures (28.16706%, 8.383717%) rounded to 4 decimals. The article's 28.17% and 8.38% are those figures to 2 decimals.
- **4 altered cells.** Rows 14, 15, 19 and 25 hold the generated value plus -0.3, +0.5, -0.1 and -0.1 (to 8 decimals). They are not counted as reproduced. Because the offsets sum to 0, the published mean stays at 28.1671 (28.167099999).
- **Fig 5.** E15 = 25.87847487 prints as 25.88, the corrected Grade I panel value (the original caption said 25.8%). E38 = 11.3 is the corrected Grade II panel value (the original caption said 11.1%).
- **Neither text says the values are simulated or random.**

`python replay.py` (NumPy only; exits non-zero on a mismatch) writes `compare.csv` and prints:

    60 of 60 claimed cells reproduced exactly (30 in column E, 30 in column H; rows 4-37, 4 altered rows listed as not claimed, each matching generated + a round offset)

### Published vs generated values (Grade I list, all 34 rows)

<table>
<tr><th>Sheet row</th><th>S.No</th><th>Published (columns E and H)</th><th>Generated, rounded as printed</th><th>Published &minus; generated</th></tr>
<tr><td>4</td><td>1</td><td>34.17832821</td><td>34.17832821</td><td>-5.74e-10</td></tr>
<tr><td>5</td><td>2</td><td>28.37256931</td><td>28.37256931</td><td>-4.66e-09</td></tr>
<tr><td>6</td><td>3</td><td>35.55872289</td><td>35.55872289</td><td>6.53e-10</td></tr>
<tr><td>7</td><td>4</td><td>43.56217657</td><td>43.56217657</td><td>8.43e-10</td></tr>
<tr><td>8</td><td>5</td><td>27.49583273</td><td>27.49583273</td><td>8.59e-10</td></tr>
<tr><td>9</td><td>6</td><td>27.49598284</td><td>27.49598284</td><td>-7.51e-10</td></tr>
<tr><td>10</td><td>7</td><td>44.07587071</td><td>44.07587071</td><td>-4.91e-09</td></tr>
<tr><td>11</td><td>8</td><td>36.65359077</td><td>36.65359077</td><td>6.89e-10</td></tr>
<tr><td>12</td><td>9</td><td>25.3442368</td><td>25.34423680</td><td>-4.52e-09</td></tr>
<tr><td>13</td><td>10</td><td>34.59750808</td><td>34.59750808</td><td>-2.41e-09</td></tr>
<tr><td><b>14</b></td><td><b>11</b></td><td><b>25.09961459</b></td><td><b>25.39961459</b></td><td><b>-3.00e-01</b></td></tr>
<tr><td><b>15</b></td><td><b>12</b></td><td><b>25.87847487</b></td><td><b>25.37847487</b></td><td><b>5.00e-01</b></td></tr>
<tr><td>16</td><td>13</td><td>31.84907122</td><td>31.84907122</td><td>-2.07e-09</td></tr>
<tr><td>17</td><td>14</td><td>12.14317675</td><td>12.14317675</td><td>1.99e-09</td></tr>
<tr><td>18</td><td>15</td><td>13.86541904</td><td>13.86541904</td><td>-2.63e-09</td></tr>
<tr><td><b>19</b></td><td><b>16</b></td><td><b>24.39562418</b></td><td><b>24.49562418</b></td><td><b>-1.00e-01</b></td></tr>
<tr><td>20</td><td>17</td><td>20.37619706</td><td>20.37619706</td><td>-4.57e-09</td></tr>
<tr><td>21</td><td>18</td><td>32.50999071</td><td>32.50999071</td><td>-2.09e-09</td></tr>
<tr><td>22</td><td>19</td><td>21.33447278</td><td>21.33447278</td><td>-4.92e-10</td></tr>
<tr><td>23</td><td>20</td><td>16.72372433</td><td>16.72372433</td><td>-1.85e-10</td></tr>
<tr><td>24</td><td>21</td><td>43.03752765</td><td>43.03752765</td><td>-8.55e-10</td></tr>
<tr><td><b>25</b></td><td><b>22</b></td><td><b>27.47242631</b></td><td><b>27.57242631</b></td><td><b>-1.00e-01</b></td></tr>
<tr><td>26</td><td>23</td><td>30.2541791</td><td>30.25417910</td><td>1.99e-09</td></tr>
<tr><td>27</td><td>24</td><td>16.60994145</td><td>16.60994145</td><td>2.23e-09</td></tr>
<tr><td>28</td><td>25</td><td>24.65933206</td><td>24.65933206</td><td>-4.40e-09</td></tr>
<tr><td>29</td><td>26</td><td>30.65094427</td><td>30.65094427</td><td>-2.03e-09</td></tr>
<tr><td>30</td><td>27</td><td>19.11294489</td><td>19.11294489</td><td>2.00e-09</td></tr>
<tr><td>31</td><td>28</td><td>33.07184893</td><td>33.07184893</td><td>-4.38e-09</td></tr>
<tr><td>32</td><td>29</td><td>24.1449704</td><td>24.14497040</td><td>-4.75e-09</td></tr>
<tr><td>33</td><td>30</td><td>26.96972741</td><td>26.96972741</td><td>3.39e-09</td></tr>
<tr><td>34</td><td>31</td><td>24.13520614</td><td>24.13520614</td><td>2.70e-09</td></tr>
<tr><td>35</td><td>32</td><td>46.57257227</td><td>46.57257227</td><td>-1.95e-09</td></tr>
<tr><td>36</td><td>33</td><td>29.51334434</td><td>29.51334434</td><td>-2.77e-09</td></tr>
<tr><td>37</td><td>34</td><td>19.96585031</td><td>19.96585031</td><td>4.06e-10</td></tr>
</table>

Bold rows are the four altered cells. `compare.csv` has the exact generated values and the same difference for column H.

## Supporting observations (`python checks.py`)

1. Column H equals column E on rows 4-37 (34 of 34) and column J equals E38:E59 (22 of 22), as written.
2. Grade I list: mean 28.167099999, sample SD 8.5099, population SD 8.3838. The sheet's `=STDEV(H4:H38)` covers the mean cell H38 as well, which gives 8.3838; the article's 8.38% therefore is not the sample SD of the 34 values (SPSS reports 8.383717 for its data).
3. Grade II list (E38:E59): mean 12.8348 and sample SD 4.3449, against the article's 12.89 and 4.34 and SPSS's 12.89091 and 4.341594. The mean would be 12.89091 if E38 were 12.5353 rather than 11.3.
4. All 56 values: min 4.34 and max 46.57 in the sheet, but SPSS (S1 File) lists min 2.70, max 50.50; mean 22.14 vs 22.16571, quartiles 13.97 / 20.34 / 28.66 vs 14.60 / 20.55 / 26.70. S1 File's summary was not computed from these 56 values as written.
5. Ages: the sheet's mean is 36.43 (range 21-56), S1 File's SPSS output gives 44.59 (22-65). Article Table 1 prints "< 50 35" and "≤ 50 21"; the sheet has 53 under 50.
6. Decimal places: 51 of the 56 column E values have 8 decimals, 3 have 7 (trailing zero dropped), E38 has 1 (11.3) and E48 has 9 (12.676489112).
7. Column D labels patients 1-33 "I" and 34-56 "II" (23), while column H lists 34 Grade I values and the article gives n = 34 and 22.

## Not explained

- **Grade II (E38:E59, 22 values).** Not reproduced. The `rngdetect` screen found no generator for the column or for the 21 values without E38 (`screen/out_*`); `screen/seed_search_grade2.py` found no NumPy legacy stream match in seeds 0-299999 (best correlation 0.86, a match would be 1.00).
- **The four altered cells.** The differences are round, sum to 0 and keep the mean. They could be later edits to the values; the repository does not show why.
- **Why the sheet's SD differs from SPSS's.** The generated SD is the population SD, while SPSS reports a sample SD; the sheet's sample SD is 8.5099.
- **Differences from the S1 File summaries** (min, max, quartiles, age).
- **File properties.** The workbook lists creation on 2024-07-05, long after the 2021 article. This is a property of the file and does not date the values.

## Open checks

- S2 File's four `.fcs` files (raw data for the Fig 5 panels) were downloaded but not analysed; they hold single-sample plots, not the 56 per-patient percentages.
- No per-patient raw FACS values are available to compare with S3 File.
- S4 File (`.xls`) was read only for context; its age column was not compared.

## Technical notes

- Generator: `numpy_legacy:normal:even`, seed 42. `np.random.randn(34)` and `np.random.normal(0, 1, 34)` give the same stream. Positions 0-33 map to sheet rows 4-37 in order.
- The screen reported two runs per column (positions 0-9 and 22-33, 44 cells) because the altered rows break the longer match. Its fit, 29.636752675 + 9.143237628 z, is the same rescaling: a = 28.1671 - 8.3837 mean(z)/std(z), b = 8.3837/std(z).
- `z.std()` is the population SD (NumPy default `ddof=0`).

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pone.0323060.s003.xlsx [Sheet1], column 'FACS EGFR VIII POSITIVE CELLS' | `np.random.seed(42)`, then `np.random.normal(29.636752675, 9.143237628, 34)` | — | 22–33 | 12 of 12 |
| F1B2 | pone.0323060.s003.xlsx [Sheet1], column 'MG Grade I' | `np.random.seed(42)`, then `np.random.normal(29.636752675, 9.143237628, 34)` | — | 22–33 | 12 of 12 |
| F1B3 | pone.0323060.s003.xlsx [Sheet1], column 'FACS EGFR VIII POSITIVE CELLS' | `np.random.seed(42)`, then `np.random.normal(29.636752674, 9.14323763, 10)` | — | 0–9 | 10 of 10 |
| F1B4 | pone.0323060.s003.xlsx [Sheet1], column 'MG Grade I' | `np.random.seed(42)`, then `np.random.normal(29.636752674, 9.14323763, 10)` | — | 0–9 | 10 of 10 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `s3_file.csv` | the data cells of S3 File, transcribed |
| `s3_summary_cells.csv` | the sheet's mean and SD formula cells with their stored values |
| `replay.py` | regenerates the Grade I list with NumPy and compares every cell; writes `compare.csv` |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | published, generated and difference for each cell of columns E and H |
| `screen/` | `rngdetect screen` outputs for Grade II and age, and the seed search for Grade II |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python screen/seed_search_grade2.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding Statement of the original 2021 article, PMC8478197; the correction notice states none). "This study was supported by the Sir Ganga Ram Hospital (SGRH) Delhi, India and funded by the Indian Council of Medical Research (ICMR), Delhi, India (No.: VIR/24/2020/ECD-I."
