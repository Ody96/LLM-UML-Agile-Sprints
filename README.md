Generation versus Update: A Comparative Study of LLM-Based UML Modeling Across Agile Sprints
Research artifacts for the comparative study by Raghad Hassn Yaqoub and Dr. Samia Abdalhamid. Case study: PfeProjectMonitoring (K. Jbeli, 2022).
Authors
- Raghad Hassn Yaqoub (رغد حسن يعقوب) — Researcher and co-author.
- Dr. Samia Abdalhamid — Academic supervisor and co-author.
Experimental design
Two LLMs (ChatGPT and Claude), two strategies (Generation and Update), six evaluated sprints (S2–S7), three runs per model–strategy–sprint combination: 72 evaluated diagram pairs. S1 contributes six baseline runs, excluded from quantitative analysis. Generation uses cumulative requirements; Update uses the previous output from the same run chain and new requirements. Each output includes a class and a sequence diagram in PlantUML.
Contents
- 01_Experimental_Materials/: retained prompts and execution protocol, 21 sprint input files, 78 run folders, and reference artifacts.
- 02_Evaluation_Materials/: eight original evaluation records, source-derived checklist extracts and scoring examples.
- 03_Statistical_Analysis/: corrected SAV dataset, saved SPSS output, Python verification script and execution log.
- FILE_MANIFEST.csv: original paths and SHA-256 checksums of retained files.
- AUDIT.md: completeness checks and known limitations.
Evaluation and reproducibility
Metrics: Internal Structural Consistency (ISC), Cross-Diagram Synchronization (CDS), Evolution Accuracy (EA). Binary checklist scoring; NRE means Not Reliably Evaluable. The analysis includes 52 numerically evaluable outputs and 20 NRE outputs. All 72 are retained for timing and evaluability. Update chain dependence and differential evaluability limit inference. Output length is deferred.
Provenance and access
This is a private staging package prepared from the supplied corrected project archive and the retained analysis files. Original code, prompts and evaluation records have not been rewritten. Paths have been organized; derived extracts are labeled. Before public release, verify third-party redistribution rights, private information and venue anonymity requirements. No license for third-party materials is implied.
