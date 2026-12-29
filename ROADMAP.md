# Computational Psychology Lab — research roadmap
Independent portfolio by Malyka Mabom | 28 December 2026

## Sequence and status
1. **B — NHANES 2017–2018 (B01–B08 complete).** B08 user-provided Colab execution verified: four cells, 28 source hashes, resulting report package. Adult depressive-symptom epidemiology, socioeconomic/behavioral correlates and responsible ML.
2. **A — OCEAN (A01–A08 complete; A08 Colab verified).** A02 saved Colab verified; A03 saved Colab verified; A04 saved Colab verified; A05 clustering and continuous reference comparison Colab verified; A06 subgroup robustness and explainability Colab verified; A07 aggregate educational explorer Colab verified (16 AppTest checks); A08 six-page research report and 29-source reproducibility checks Colab verified.
3. **C — NSCH (C01–C08 Colab verified).** C01 corrected 2023 topical acquisition and audit Colab verified (55,162 rows, 24 frequency bins, 8 skip checks); C02 harmonization/SQLite Colab verified (45,693 primary age-domain rows, zero SQL–Python discrepancies, six poverty implicates, verified survey weights and strata); C03 weighted ADHD/anxiety/depression and healthcare access EDA Colab verified (11 cells, full design Taylor variance, six pooled poverty implicates); C04 weighted regression and missing-data sensitivity Colab verified (120 converged fits, nine primary contrasts, six pooled poverty implicates, 36 sensitivity contrasts); C05 retrospective ADHD educational modeling Colab verified (14 cells, four disjoint splits, RF selected by validation AP, weighted test ROC-AUC 0.6473/AP 0.1737; no clinical use); C06 subgroup error, calibration and explainability Colab verified (16 cells, exact grouped SHAP, 20 supported subgroup rows, six ablations; no deployment); C07 aggregate dashboard Colab verified (five cells, 28 verified hashes, seven pages, 27 AppTest checks); C08 report Colab verified (four cells, 36 verified aggregate sources, six-page report, eight-entry reproducibility package).
4. **Unified dashboard and portfolio — deployed publicly and live-verified.** [Launch dashboard](https://computational-psychology-lab.streamlit.app/). Verified 28 December 2026 on Python 3.12: all seven navigation sections rendered and public/searchable sharing confirmed. Seven research sections, 78 hash-verified aggregate sources, 83 AppTest checks. Separate dataset views, model fairness, reports, provenance and documented limitations. No participant linkage across independent samples; no cross-dataset causal or individual prediction claims.
5. **D — ADHD-200 D01 executed on official INDI RawDataBIDS.** [Notebook](notebooks/adhd200/D01_ADHD200_Data_Acquisition_and_Audit.ipynb), [audit](reports/adhd200/d01/audit_summary.md). Seven code cells passed with live acquisition, 19 pinned tables, 961 inventory IDs, 100 exact duplicate excess rows and one conflicting ID group quarantined; 960 retained. Metadata-only imaging inventory, no images downloaded. Personal Colab run pending, no D02 yet. Terms/disclosure review required before publishing derived tables.
6. **Future expansion and access gates:**

| Branch | Dataset and research opportunity | Access gate | Proposed first stage |
|---|---|---|---|
| D | ADHD-200 — phenotypic and neuroimaging features, site effects and classification validation | INDI/NITRC; review current source terms and registration requirements; non-commercial research restrictions | D01 executed; D02 integration and feature governance next after Colab verification |
| E | ABCD Study — longitudinal cognition, behavioral and mental health development | NIH Brain Development Cohorts Data Hub; application and approved institutional/controlled access, terms and secure environment before downloading | E01 access and protocol readiness; longitudinal visit schema and participant/family-aware modeling plan |
| F | MIMIC-IV — hospital readmission and healthcare outcomes | PhysioNet credentialing, required training and signed DUA; authorized computing only | F01 access and cohort/outcome specification; distinct healthcare branch with patient-disjoint splits, temporal leakage checks and documented censoring |

## Official sources
- OCEAN: https://openpsychometrics.org/_rawdata/ ; https://ipip.ori.org/New_IPIP-50-item-scale.htm
- NHANES: https://wwwn.cdc.gov/nchs/nhanes/
- NSCH: https://www.census.gov/programs-surveys/nsch/data/datasets.html
- ADHD-200: https://fcon_1000.projects.nitrc.org/indi/adhd200/
- ABCD: https://nda.nih.gov/abcd?chapter=download-data ; https://www.nbdc-datahub.org (ABCD 6.0 transition)
- MIMIC-IV: https://physionet.org/content/mimiciv/3.1/

## Scope and governance
Keep dataset-specific notebooks and metadata versioned; publish only permitted and disclosure-reviewed aggregates. Do not commit participant-level records, credentials, restricted data derivatives or trained model binaries. Review each data-use agreement before cloud tools or AI processing; use only explicitly authorized environments. Future access is not presumed, and ABCD/MIMIC cannot simply be downloaded into public Colab. No clinical decision support or diagnostic claims. Keep prospective faculty-supervised work separate; no private research materials or implied affiliation or approval. Cross-study synthesis may compare research questions and methods, not link respondents or pool incompatible outcomes.
