# Decision: proceed only with a focal SST-subtype line

**Decision of 6 December 2026: proceed with a focal validation step for SST interneuron subtypes; keep the broad per-gene expression screening in bulk tissue closed.** The new line is distinct: it measures the proportion of cell types identified in single-nucleus data, instead of looking for differentially expressed genes in aggregated tissue. The aggregate signal justifies one more focused test, but does not confirm cell loss or a clinical finding.

## What the reanalysis found

I reanalysed public cell metadata from seven snRNA-seq cohorts (469 donors: 298 controls and 171 cases) and a separate Xenium dataset (24 donors: 12 per group). The pre-specified primary test was the proportion of the Sst_25 subtype among quality-control-approved neuronal cells, with per-donor regression adjusted for age and sex and meta-analysis by cohort. The four SST subtypes highlighted by the source (Sst_2, Sst_3, Sst_22 and Sst_25), summed into a secondary outcome, had lower relative abundance in SCZ in all seven cohorts: OR 0.76 (95% CI 0.63–0.92; p=0.013). Excluding the two smaller cohorts, the direction persisted in the remaining five: OR 0.77 (0.62–0.96; p=0.030). These effects refer to the proportion of captured cells, not histological counts.

The primary target, Sst_25 alone, was less conclusive in the snRNA-seq meta-analysis: OR 0.82 (0.61–1.09; p=0.143), with a negative direction in six of seven cohorts. In the sensitivity analysis without the two smallest cohorts, the interval also included no difference (OR 0.83; 0.59–1.16; p=0.198). In the four individual tests, Sst_2 and Sst_3 had nominal p values below 0.05, but none of the four passed BH-FDR at 5% in this reanalysis (q=0.062 for Sst_2/Sst_3; q=0.152 for Sst_22/Sst_25).

In the separately analysed Xenium sample, Sst_25 showed a lower relative proportion in SCZ: OR 0.46 (95% CI 0.28–0.78; p=0.0057). It is a cross-modality check within the same data project, not an independent external replication of the source publication.

![Cohort effects and meta-analyses for Sst_25 and the four-subtype aggregate](results/SST_relative_abundance_forest.png)

## Why the decision is limited

The result supports continuing **only** with the cell-composition hypothesis for SST subtypes. The primary subtype Sst_25 did not reach significance in the snRNA-seq meta-analysis. In addition, 63 of 469 snRNA-seq donors (13.4%) had no Sst_25 cell captured after the quality filter; this makes the estimate for this rare subtype sensitive to sampling. Subtype classification is also less reliable for some types in the Xenium panel: the source reports F1 of 0.81 for Sst_25, but 0.45 for Sst_22 and 0.44 for Sst_20 [1].

The public v2 table does not provide PMI, so the reanalysis did not adjust for it. A lower proportion in captured nuclei may reflect differences in capture, sampling or classification and does not by itself demonstrate a reduction in the absolute number of neurons. The released metadata come from the same donor sets used in the preprint; therefore, although the per-donor calculation and the model are a new computational reanalysis, they do not constitute an independent replication. The source of 22 September 2026 is a preprint not yet peer reviewed [1].

The next continuation criterion should be a focal validation in independent donors, with SST subtype identification, PMI metadata and an orthogonal measure of cell composition. I do not recommend reopening the broad search for genes in bulk. The earlier screening remains aborted, as in the [bulk expression screening report](./NOTES_sources_and_results.md).

## Provenance and files

The analysis used `cell_metadata.parquet` v2 from Zenodo, released on 16/09/2026 under CC BY 4.0 [2]. I chose v2 because the project repository states that v1 had label inconsistencies across files [3]. The file received (53,610,605 bytes) had MD5 `4e72994e55a2e28a1fe189e0652fa826`, identical to the published checksum. The protocol was frozen before the analysis; its SHA-256 is `ad0fc7cabc56b18a8c74aec80a226dcd8fe8961244ebfeb03a1124d6c7721043`.

- Protocol v1.0: [SCZ_SST_abundance_v1.0.md](protocols/SCZ_SST_abundance_v1.0.md).
- Main code: [analyze_SST_abundance.py](code/analyze_SST_abundance.py); post-analysis exploratory sensitivity: [sensitivity_SST_exclude_smallcohorts.py](code/sensitivity_SST_exclude_smallcohorts.py); plot: [make_SST_forest_plot.py](code/make_SST_forest_plot.py).
- Results: [JSON summary](results/SST_abundance_analysis_summary.json), [snRNA-seq cohort effects](results/SST_snRNA_cohort_effects.csv), [Xenium effects](results/SST_Xenium_effects.csv), [donor-level counts](results/SST_donor_level_counts.csv), [sensitivity without the two smallest cohorts](results/SST_large_cohorts_sensitivity.json) and [forest plot](results/SST_relative_abundance_forest.png).
- Dependencies run: Python 3.12.3, pandas 2.3.3, pyarrow 22.0.0, statsmodels 0.15.0 and SciPy 1.18.1. The test is for research/study only, not a medical or clinical result.

**Note on temporal scope:** during the initial exploratory check, two pages of articles published before September 2026 were opened. Their contents were not used in the hypothesis, the analysis or the conclusion of this report. The substantive bibliographic sources below are the September 2026 preprint and the v2 data deposit released that month.

## References

[1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13622044/ "Endresz et al., Selective depletion of upper-layer somatostatin interneuron subtypes in schizophrenia, bioRxiv, 22 Sep 2026 (preprint)"
[2]: https://zenodo.org/records/22802546 "Endresz et al., cell-level annotations and differential expression data, Zenodo v2, 16 Sep 2026, CC BY 4.0"
[3]: https://github.com/stripathy/scz_celltype_paper "Repository for the September 2026 SST-subtype study and release notes on Zenodo versions"
