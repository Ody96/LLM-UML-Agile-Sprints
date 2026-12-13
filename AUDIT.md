# Packaging audit

- 78 run folders checked: 6 baseline, 72 evaluated; all saved prompts, class/sequence code files, raw responses and run records present (S1 prompts at model level). No zero-byte files in the corrected uploaded project archive.
- All 72 run records’ recorded response-time strings match the corrected SAV dataset.
- 216 ISC/CDS/EA entries across 72 rows in the eight consolidated Word evaluation tables match the SAV, including missing NRE values (tolerance 0.011 percentage points for displayed rounding).
- Python verifier re-executed against the retained SAV: group summaries, exact p-values, effect sizes, bootstrap intervals and Wilcoxon values match the paper’s reported results.
- The nested `Sprint_07.zip` is an older archive of all sprint folders: 596 identical files and four differing files, superseded by the outer corrected archive (S3 ChatGPT Generation R3 class/sequence/raw response; S4 ChatGPT Generation R3 sequence). It was not copied. The Excel `~$` temporary lock file was also excluded.
- Original retained files are byte-for-byte unchanged, as tracked by `FILE_MANIFEST.csv`. Folder paths were normalized for navigation.
- No full PlantUML rendering or renewed manual diagram scoring was performed in this audit.
- A full standalone S4 checklist and complete item-by-item ISC/CDS scoring matrices are not present in the supplied evaluation records. Extracts do not invent missing evidence.
- Sprint_01/Claude/Generation/Run3/sequence.txt: saved code lacks one or more standard PlantUML boundary markers. Preserved without repair.
- Reference artifacts and requirements are subject to rights review; the repository should remain private pending clearance and conference anonymity checks.
