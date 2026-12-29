# D03 — statistical EDA and MRIQC feature audit

Executed December 28, 2026 (Central time), Python 3.12.16. All 11 code cells passed; 19 pinned phenotypic table hashes and ten raw imaging listing hashes matched D01/D02. D02 Git blob verified. The code recreates the cohort and retains source-defined unknown labels.

Methods: age and recorded-sex summaries by source-coded diagnosis/institution; six exploratory rank, contingency, and within-institution permutation tests with Holm adjustment; coded vs structural missingness, extreme unknown-label bounds and sensitivity excluding explicitly named legacy test rows. Official MRIQC BOLD JSON derivatives matched by exact raw scan path and unique participant; deterministic phenotype-blind subset capped at 12 per institution. Seven MRIQC image quality/acquisition fields validated. No MRI voxels, connectivity, anatomy, clinical predictions or models. 16-entry private aggregate archive ZIP integrity verified. Derivative hashes recorded at runtime (not pre-pinned).

No derived clinical/statistical tables are published here; data-use/disclosure review remains necessary. Public notebook output-cleared; personal Colab run not independently verified yet. No participant identifiers or records, files with personal features, trained models, or prospective faculty research materials committed.

[Notebook](../../../notebooks/adhd200/D03_ADHD200_Statistical_EDA_and_Neuroimaging_Features.ipynb) | [Official ADHD-200 source](https://fcon_1000.projects.nitrc.org/indi/adhd200/) | [MRIQC methodology](https://doi.org/10.1371/journal.pone.0184661)
