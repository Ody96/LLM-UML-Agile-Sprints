# Generation versus Update: A Comparative Study of LLM-Based UML Modeling Across Agile Sprints

Research artifacts for the comparative study of LLM-based UML modeling across successive Agile sprints.

## Authors

- **Raghad Hassn Yaqoub** — Researcher and Co-author.
- **Dr. Samia Abdalhamid** — Academic Supervisor and Co-author.

## Case Study

PfeProjectMonitoring (K. Jbeli, 2022).

## Experimental Design

- Models: ChatGPT and Claude.
- Strategies: Generation and Update.
- Baseline: Sprint 1.
- Evaluated sprints: Sprints 2–7.
- Three runs per model–strategy–sprint combination.
- Total: 72 evaluated UML diagram pairs.
- Diagrams: UML Class and Sequence Diagrams.
- Modeling language: PlantUML.

## Repository Contents

- **01_Experimental_Materials:** Prompt templates, sprint requirements, generated outputs, and reference artifacts.
- **02_Evaluation_Materials:** Evaluation records, available checklist extracts, and scoring examples.
- **03_Statistical_Analysis:** Corrected dataset, SPSS results, and Python analysis scripts.
- **FILE_MANIFEST.csv:** File inventory and SHA-256 checksums.
- **AUDIT.md:** Completeness checks and documented limitations.

## Evaluation Metrics

- Internal Structural Consistency (ISC).
- Cross-Diagram Synchronization (CDS).
- Evolution Accuracy (EA).
- Diagram Evaluability (NRE).
- Execution Time.

## Evaluation and Reproducibility

The evaluation includes 52 numerically evaluable outputs and 20 Not Reliably Evaluable (NRE) outputs. All 72 outputs are retained for execution time and evaluability analyses.

Update chain dependence and differential evaluability limit statistical inference. Output length analysis is deferred to the extended study.

## Data Provenance and Access

Original experimental prompts, generated code, and evaluation records are preserved. Derived materials are identified separately.

The repository remains private pending verification of third-party redistribution rights and conference review requirements.

## Final Dataset and Statistical Reproducibility

The final dataset used in the conference paper is `Realresults_Corrected_1.sav`.

A scoring correction was made for Sprint 4, ChatGPT, Update, Run 1, following a review of the original UML diagrams and the adopted semantic-equivalence criteria.

The correction, supporting evidence, and affected statistical results are documented in `02_Evaluation_Materials/Evaluation_Records/Evaluation_Corrections_Log.md`.

The updated SPSS results and Python verification files are available in `03_Statistical_Analysis/`.

Previous dataset versions and evaluation records are retained for transparency and traceability. Detailed item-level evaluation records are available where retained; their coverage is not exhaustive.
