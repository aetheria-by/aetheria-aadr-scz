# Pre-specified protocol — Sst_25 abundance in schizophrenia

**Identifier:** AADR-SCZ-SST-2026-12-06 v1.0  
**Status:** frozen before the computational analysis; version and hash will be recorded in the result.  
**Objective:** to test a focal hypothesis of cellular composition, distinct from the previous gene-wise differential expression screen in bulk tissue.

## Hypothesis and outcome

Primary hypothesis: the proportion of cells of the neuronal subtype Sst_25 among all neuronal cells assessed is lower in SCZ cases than in controls. The hypothesis was chosen from the pre-print of 22/09/2026, which reports abundance changes in upper-layer SST subtypes and spatial validation for some of them; the pre-print is not treated as clinical evidence nor as a peer-reviewed publication.

Unit of analysis: donor, not cell. Outcome per donor: empirical log-odds of Sst_25 versus other neuronal cells, `log((n_Sst25 + 0,5)/(n_neurônios - n_Sst25 + 0,5))`, using only cells approved by quality control (`qc_pass`) and harmonised cell labels from version v2 of the repository. The spatial Xenium cohort will be analysed separately as a modality check, not combined with snRNA-seq.

## Model

In each of the seven snRNA-seq cohorts, fit a linear regression of the log-odds on diagnosis (SCZ versus control), standardised age and sex. Age/sex will be included when observed; the public table does not include PMI, so this reprocessing cannot adjust for PMI. Exclude from an adjusted regression donors without diagnosis or required covariates and record the numbers per cohort. Exclude a cohort from the meta-analysis if either group is missing or if there are fewer than 5 donors in any group after the filters.

Combine cohort estimates in a REML random-effects meta-analysis with the Hartung–Knapp test; show also each individual effect, 95% interval, heterogeneity and the proportion of negative signs. Primary test two-sided, α=0,05. Pre-specified secondary measures: (i) log-odds for the sum of the four subtypes that the pre-print reports with FDR<0,05 (Sst_2, Sst_3, Sst_22, Sst_25), meta-analysed in the same way; (ii) estimates for each of the four subtypes, with BH within that family of four. The Xenium check of Sst_25 is a descriptive/separate estimate.

## Provenance and limits

Primary source: `cell_metadata.parquet`, version v2, DOI 10.5281/zenodo.22802546, open repository under CC BY 4.0. The source article/preprint brings together seven snRNA-seq datasets and one Xenium dataset; the reanalysis uses the annotations and samples published by that group. Therefore, the calculation is an auditable reanalysis of the same donors/datasets, not independent replication. There are no raw gene counts in the metadata file, and the proportion of captured nuclei does not equate directly to the histological count of cells in vivo. The results are for research/study only, not medical or clinical.

Sources recorded on 06/12/2026:
- Pre-print: https://www.biorxiv.org/content/10.64898/2026.09.18.752621v1.full.pdf
- Data v2 (CC BY 4.0): https://zenodo.org/records/22802546
- Published analysis code: https://github.com/stripathy/scz_celltype_paper
