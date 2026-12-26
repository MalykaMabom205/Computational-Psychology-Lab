# Computational Psychology Lab — research roadmap
Independent portfolio by Malyka Mabom | 26 December 2026

## Sequence and status
1. **B — NHANES 2017–2018 (B01–B08 complete).** B08 user-provided Colab execution verified: four cells, 28 source hashes, resulting report package. Adult depressive-symptom epidemiology, socioeconomic/behavioral correlates and responsible ML.
2. **A — OCEAN (A01–A03 executed; A04–A08 planned).** A02 saved Colab verified; A03 statistical EDA executed with pinned-source and score parity checks; A04 reliability, exploratory factor analysis and held-out confirmatory checks where defensible; A05 clustering and stability versus continuous scores; A06 subgroup robustness and explainability; A07 aggregate educational explorer; A08 research report.
3. **C — NSCH (C01–C08 planned).** C01 official public-use data/year acquisition and audit; C02 harmonization/SQL with documented survey variables and weights; C03 weighted ADHD/anxiety/depression and healthcare access EDA; C04 weighted regression and missing-data sensitivity; C05 leakage-safe modeling (if defensible); C06 subgroup error, calibration and explainability; C07 aggregate dashboard; C08 report.
4. **Unified dashboard and portfolio.** Separate dataset tabs, methods, provenance, aggregate results and documented limitations. No participant linkage across independent samples; no cross-dataset causal or individual prediction claims.
5. **Future expansion (not acquired, approved or started):**

| Branch | Dataset and research opportunity | Access gate | Proposed first stage |
|---|---|---|---|
| D | ADHD-200 — phenotypic and neuroimaging features, site effects and classification validation | INDI/NITRC; review current source terms and registration requirements; non-commercial research restrictions | D01 release, phenotypic/imaging inventory, site and label audit; site-disjoint validation planning |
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
