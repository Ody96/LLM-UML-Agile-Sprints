# Evaluation Corrections Log

## EC-001 — Sprint 4 / ChatGPT / Update / Run 1

**Date of review:** 13 December 2026  
**Scope:** Project 1 (PfeProjectMonitoring), Add Category scenario.  
**Status:** Correction accepted by the researcher during the review before conference submission. Original evaluation records and generated artifacts are retained.

### Original record and evidence

The original record, `Sprint_4 Documented Evaluation Final.docx` (in this directory), reports CDS = 5/6 (83.33%) and identifies the deduction as: “Main CDS deduction: category-existence counterpart was not explicit in the class model.”

The original generated outputs are in `01_Experimental_Materials/Generated_Outputs/Sprint_04/ChatGPT/Update/Run1/` (relative to the repository root):

- [Class PlantUML code](../../01_Experimental_Materials/Generated_Outputs/Sprint_04/ChatGPT/Update/Run1/class.puml.txt), lines 163–186: the `ApplicationDatabase` class includes `+ categoryExists()` at line 179.
- [Sequence PlantUML code](../../01_Experimental_Materials/Generated_Outputs/Sprint_04/ChatGPT/Update/Run1/sequence.puml.txt), lines 7 and 20: `Database` denotes `Application Database`, and `BackEnd -> Database : Check if category exists` calls that responsibility.

Under the existing sequence-to-class semantic-equivalence rule, the operation and receiving responsibility correspond. The sole recorded CDS deduction is therefore removed. The other recorded decisions are retained; this is a targeted correction, not a new independent evaluation of all six items or all runs. The historical cause of the deduction is unknown.

### Recorded changes

| Metric | Original | Corrected |
|---|---:|---:|
| ISC | 100% | 100% |
| CDS | 5/6 (83.33%) | 6/6 (100%) |
| EA | 7/7 (100%) | 7/7 (100%) |
| Overall | 94.44% | 100% |
| Execution time | 20.08 s | 20.08 s |

### Data and reproducibility

The original dataset is retained at `03_Statistical_Analysis/Dataset/Realresults_Corrected.sav`. The active dataset for the corrected conference analysis is [Realresults_Corrected_1.sav](../../03_Statistical_Analysis/Dataset/Realresults_Corrected_1.sav).

A comparison of the two local SAV files using the study's file-specific Python reader found differences only in CDS and Overall for the identified run (72 rows in both datasets). No other recorded variables changed. This verifies the data revision, not the validity of every historical scoring decision.

| Statistic (ChatGPT Update CDS, or model comparison within Update) | Corrected value |
|---|---:|
| Evaluable ChatGPT cases | 9 |
| Mean CDS | 100.00% |
| Sample SD (percentage points) | 0.00 |
| Mann–Whitney U (smaller U) | 9.00 |
| Two-sided exact permutation p (absolute deviation from null mean, ties retained) | .0048 |
| Rank-biserial correlation (positive favors higher ChatGPT scores) | .714 |
| Exploratory 95% cluster-bootstrap CI | [.500, 1.000] |

ChatGPT Update CDS is now constant; Shapiro–Wilk is not meaningfully computed for that group. Generation results, EA, ISC, evaluability and response time are unaffected by the data correction. Update inference remains exploratory because of chain dependence and differential evaluability.

For the corrected Python results, run the following from the repository root (with NumPy, pandas and SciPy installed):

```sh
python 03_Statistical_Analysis/Python_Scripts/verify_statistical_results.py 03_Statistical_Analysis/Dataset/Realresults_Corrected_1.sav
```

The explicit dataset argument is important: the script's default filename refers to the historical dataset. The corresponding output is `03_Statistical_Analysis/Python_Scripts/Statistical_Reproduction_Final.txt`. The researcher also reran the affected SPSS tests and reported saving their output as `SPSS_Final_Results_After_Correction.spv`; the saved SPV file itself was not inspected in this review. SPSS's legacy exact significance (not corrected for ties) is not the same calculation as the reported tie-aware permutation p-value.

### Local dataset fingerprints (SHA-256)

- Historical `Realresults_Corrected.sav`: `5585282b0ee48c725fdf9ff9e95b5c3354b56ae1a75703e935d0f50c2e468f87`
- Corrected `Realresults_Corrected_1.sav`: `bd1758d1e2c483245a1989b98e3d3b2e01dbea6a603f1d35a7a610716c434355`

These identify the locally inspected files. The private GitHub copies were not independently inspected.
