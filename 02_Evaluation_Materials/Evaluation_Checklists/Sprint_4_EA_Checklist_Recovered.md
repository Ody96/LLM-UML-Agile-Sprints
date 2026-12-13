# Sprint 4 — Recovered EA Checklist

**Scope:** Task Priority and Category Management; target sequence: Add Category.

**Status:** Retrospective transcription of the retained Sprint 4 evaluation record. This document is supplementary documentation, not a new assessment, and does not replace the original manual evaluation or change its scores. The historical ChatGPT record uses the name “Evolutionary Accuracy”; the paper uses “Evolution Accuracy (EA)”.

## 1. Fixed EA checklist recovered from the historical record

| ID | Evaluation item (original wording) | Requirement reference |
|---|---|---|
| EA1 | Create category | 5.1 |
| EA2 | Modify category information | 5.2 |
| EA3 | Delete category | 5.3 |
| EA4 | Create priority | 6.1 |
| EA5 | Modify priority information | 6.3 |
| EA6 | Delete priority | 6.2 |
| EA-P | Preserve valid unaffected Sprint 1-3 elements | Cumulative Sprint 1–3 requirements |

Scoring: Yes = 1; No = 0. For a completed seven-item assessment, EA (%) = 100 × sum of item scores / 7. The original requirements are the primary source of truth; differences from the reference models are not automatically errors. The sequence scenario is restricted to Add Category; the other functions are not required in that sequence diagram. The historical checklist includes preservation for both Generation and Update.

## 2. ChatGPT — EA scoring reconstructed from retained totals and explicit deduction notes

| Item | Generation R1 | Generation R2 | Generation R3 | Update R1 | Update R2 | Update R3 |
|---|---:|---:|---:|---:|---:|---:|
| EA1 | 1 | 1 | 1 | 1 | 1 | 1 |
| EA2 | 1 | 1 | 1 | 1 | 1 | 1 |
| EA3 | 1 | 1 | 1 | 1 | 1 | 1 |
| EA4 | 1 | 1 | 1 | 1 | 1 | 1 |
| EA5 | 1 | 1 | 1 | 1 | 1 | 1 |
| EA6 | 1 | 1 | 1 | 1 | 1 | 1 |
| EA-P | 1 | 0 | 1 | 1 | 1 | 1 |
| Correct/total | 7/7 | 6/7 | 7/7 | 7/7 | 7/7 | 7/7 |
| EA (%) | 100 | 85.71 | 100 | 100 | 100 | 100 |

The original report explicitly identifies a single preservation deduction in Generation R2: ProjectBacklog and Sprint, valid Sprint 3 elements, were not represented as Class elements. Full-credit runs are recorded as covering all seven items. The binary matrix above is logically derived from the retained totals and notes; it is not claimed to be an original item-by-item worksheet or an independent reinspection of the UML outputs.

## 3. Claude — retained EA results from the consolidated Sprint 4 record

| Strategy | Run | Recorded EA | Evidence status |
|---|---|---|---|
| Generation | R1 | 100% | Aggregate result retained |
| Generation | R2 | 100% | Aggregate result retained |
| Generation | R3 | 100% | Aggregate result retained |
| Update | R1 | 100% | Aggregate result retained |
| Update | R2 | Not completed / no numeric score in record | Structured checklist review indicated; Level 3 — NRE |
| Update | R3 | Not completed / no numeric score in record | Structured checklist review indicated; Level 3 — NRE |

The consolidated record does not provide a complete Claude EA item-by-item worksheet or explicit denominators for the full-credit runs. No individual Claude scores or missing numeric values have been newly assigned. NRE is not a zero score. Confirm the item-level evidence against the retained outputs and original human decisions before supplementing this section. The fact that ISC/CDS were recorded as NRE does not by itself establish that EA was impossible to assess.

## 4. Provenance and remaining work

- Historical record recovered from prior work: `../Evaluation_Records/Sprint_4_ChatGPT_All_Runs_Evaluation.docx` (24 October 2026), sections 1–4, especially the fixed EA checklist and Generation R2 notes.
- Consolidated record: `../Evaluation_Records/Sprint_4 Documented Evaluation Final.docx`, sections 1–4.
- Requirements: `../../01_Experimental_Materials/Sprint_Requirements/Sprint_04/S04_new_requirements .txt`, `S04_cumulative_requirements.txt`, and `S04_target_sequence.txt`.
- The requirement-ID column was added in this supplementary transcription by matching the original checklist to the retained backlog. The original checklist wording and scores were preserved.
- This document recovers the EA checklist only. Full ISC/CDS item-level evidence, Claude EA item-level confirmation, and NRE documentation remain separate follow-up tasks. Human review is required before treating newly reconstructed evidence as an authoritative evaluation record.
