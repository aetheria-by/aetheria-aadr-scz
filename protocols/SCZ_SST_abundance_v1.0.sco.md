# Protocol set oot aforehaun — Sst_25 abundance in schizophrenia

**Identifier:** AADR-SCZ-SST-2026-12-06 v1.0  
**Status:** frozen afore the computational analysis; version an hash will be written doon in the result.  
**Aim:** tae test a focal hypothesis aboot cellular composition, different fae the earlier gene-by-gene differential expression screen in bulk tissue.

## Hypothesis an ootcome

Primary hypothesis: the proportion o cells o the neuronal subtype Sst_25 amang aw the neuronal cells assessed is lower in SCZ cases than in controls. The hypothesis wis chosen fae the pre-print o 22/09/2026, that reports abundance chynges in upper-layer SST subtypes an spatial validation for some o thaim; the pre-print isnae treatit as clinical evidence nor as a peer-reviewed publication.

Unit o analysis: donor, no cell. Ootcome per donor: empirical log-odds o Sst_25 versus ither neuronal cells, `log((n_Sst25 + 0,5)/(n_neurônios - n_Sst25 + 0,5))`, uisin anely cells approved by quality control (`qc_pass`) an harmonised cell labels fae version v2 o the repository. The spatial Xenium cohort will be analysed separately as a modality check, no combined wi snRNA-seq.

## Model

In ilka ane o the seven snRNA-seq cohorts, fit a linear regression o the log-odds on diagnosis (SCZ versus control), standardised age an sex. Age/sex will be includit whan observed; the public table disnae include PMI, sae this reprocessin cannae adjust for PMI. Exclude fae an adjusted regression donors withoot diagnosis or required covariates an write doon the numbers per cohort. Exclude a cohort fae the meta-analysis if either group is missin or if there are fewer than 5 donors in ony group efter the filters.

Combine cohort estimates in a REML random-effects meta-analysis wi the Hartung–Knapp test; shaw an aw ilka individual effect, 95% interval, heterogeneity an the proportion o negative signs. Primary test twa-sided, α=0,05. Secondary measures set oot aforehaun: (i) log-odds for the sum o the fower subtypes that the pre-print reports wi FDR<0,05 (Sst_2, Sst_3, Sst_22, Sst_25), meta-analysed in the same wey; (ii) estimates for ilka ane o the fower subtypes, wi BH within that faimily o fower. The Xenium check o Sst_25 is a descriptive/separate estimate.

## Provenance an limits

Primary source: `cell_metadata.parquet`, version v2, DOI 10.5281/zenodo.22802546, open repository unner CC BY 4.0. The source article/preprint brings thegither seven snRNA-seq datasets an ane Xenium dataset; the reanalysis uises the annotations an samples published by that group. Sae, the calculation is an auditable reanalysis o the same donors/datasets, no independent replication. There are nae raw gene counts in the metadata file, an the proportion o captured nuclei disnae equate directly tae the histological coont o cells in vivo. The results are for research/study anely, no medical or clinical.

Sources recordit on 06/12/2026:
- Pre-print: https://www.biorxiv.org/content/10.64898/2026.09.18.752621v1.full.pdf
- Data v2 (CC BY 4.0): https://zenodo.org/records/22802546
- Code o the published analysis: https://github.com/stripathy/scz_celltype_paper
