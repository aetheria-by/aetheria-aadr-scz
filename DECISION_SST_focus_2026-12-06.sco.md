# Decesion: gang forrit juist wi a focal SST-subtype line

**Decesion o 6 December 2026: gang forrit wi a focal validation step for SST interneuron subtypes; keep the braid per-gene expression screenin in bulk tissue shut.** The new line is sindry: it meisures the proportion o cell types identifeed in single-nucleus data, insteid o luikin for differentially expressed genes in aggregatit tissue. The aggregate signal richtifies ae mair focused test, but disna confirm cell loss or a clinical findin.

## Whit the reanalysis fand

I reanalysit public cell metadata frae seiven snRNA-seq cohorts (469 donors: 298 controls an 171 cases) an a sindry Xenium dataset (24 donors: 12 per group). The pre-specified primary test wis the proportion o the Sst_25 subtype amang quality-control-approved neuronal cells, wi per-donor regression adjustit for age an sex an meta-analysis by cohort. The fower SST subtypes heichlichtit by the soorce (Sst_2, Sst_3, Sst_22 an Sst_25), summt intae a secondary ootcome, haed lawer relative abundance in SCZ in aw seiven cohorts: OR 0.76 (95% CI 0.63–0.92; p=0.013). Excludin the twa smawer cohorts, the direction bade in the remainin five: OR 0.77 (0.62–0.96; p=0.030). Thir effects refer tae the proportion o capturt cells, no histological coonts.

The primary target, Sst_25 alane, wis less conclusive in the snRNA-seq meta-analysis: OR 0.82 (0.61–1.09; p=0.143), wi a negative direction in sax o seiven cohorts. In the sensitivity analysis wioot the twa smawest cohorts, the interval an aw includit nae difference (OR 0.83; 0.59–1.16; p=0.198). In the fower individual tests, Sst_2 an Sst_3 haed nominal p values ablow 0.05, but nane o the fower passit BH-FDR at 5% in this reanalysis (q=0.062 for Sst_2/Sst_3; q=0.152 for Sst_22/Sst_25).

In the Xenium sample analysit on its ain, Sst_25 shawed a lawer relative proportion in SCZ: OR 0.46 (95% CI 0.28–0.78; p=0.0057). It is a cross-modality check in the same data project, no an independent external replication o the soorce publication.

![Cohort effects an meta-analyses for Sst_25 an the fower-subtype aggregate](results/SST_relative_abundance_forest.png)

## Why the decesion is leemitit

The result supports gaun on **juist** wi the cell-composition hypothesis for SST subtypes. The primary subtype Sst_25 didna reach significance in the snRNA-seq meta-analysis. Forby, 63 o 469 snRNA-seq donors (13.4%) haed nae Sst_25 cell capturt efter the quality filter; this maks the estimate for this rare subtype sensitive tae samplin. Subtype classification is an aw less reliable for sum types in the Xenium panel: the soorce reports F1 o 0.81 for Sst_25, but 0.45 for Sst_22 an 0.44 for Sst_20 [1].

The public v2 table disna gie PMI, sae the reanalysis didna adjust for it. A lawer proportion in capturt nuclei micht reflect differences in capture, samplin or classification an disna by itsel shaw a reduction in the absolute nummer o neurons. The released metadata come frae the same donor sets uised in the preprint; sae, awtho the per-donor calculation an the model are a new computational reanalysis, thay dinna mak an independent replication. The soorce o 22 September 2026 is a preprint no yet peer reviewit [1].

The next continuation criterion shuid be a focal validation in independent donors, wi SST subtype identification, PMI metadata an an orthogonal meisure o cell composition. I dinna recommend reopenin the braid search for genes in bulk. The earlier screenin bides abortit, as in the [bulk expression screenin report](./NOTES_sources_and_results.md).

## Provenance an files

The analysis uised `cell_metadata.parquet` v2 frae Zenodo, released on 16/09/2026 under CC BY 4.0 [2]. I chose v2 acause the project repository says that v1 haed label inconsistencies athort files [3]. The file that cam in (53,610,605 bytes) haed MD5 `4e72994e55a2e28a1fe189e0652fa826`, identical tae the published checksum. The protocol wis frozen afore the analysis; its SHA-256 is `ad0fc7cabc56b18a8c74aec80a226dcd8fe8961244ebfeb03a1124d6c7721043`.

- Protocol v1.0: [SCZ_SST_abundance_v1.0.md](protocols/SCZ_SST_abundance_v1.0.md).
- Heid code: [analyze_SST_abundance.py](code/analyze_SST_abundance.py); post-analysis exploratory sensitivity: [sensitivity_SST_exclude_smallcohorts.py](code/sensitivity_SST_exclude_smallcohorts.py); plot: [make_SST_forest_plot.py](code/make_SST_forest_plot.py).
- Results: [JSON summary](results/SST_abundance_analysis_summary.json), [snRNA-seq cohort effects](results/SST_snRNA_cohort_effects.csv), [Xenium effects](results/SST_Xenium_effects.csv), [donor-level coonts](results/SST_donor_level_counts.csv), [sensitivity wioot the twa smawest cohorts](results/SST_large_cohorts_sensitivity.json) an [forest plot](results/SST_relative_abundance_forest.png).
- Dependencies rinnin: Python 3.12.3, pandas 2.3.3, pyarrow 22.0.0, statsmodels 0.15.0 an SciPy 1.18.1. The test is juist for research/study, no a medical or clinical result.

**Note anent temporal scope:** durin the first exploratory check, twa pages o articles published afore September 2026 wir opent. Thir contents wirna uised in the hypothesis, the analysis or the conclusion o this report. The substantive bibliographic soorces ablow are the September 2026 preprint an the v2 data deposit released that munth.

## References

[1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13622044/ "Endresz et al., Selective depletion of upper-layer somatostatin interneuron subtypes in schizophrenia, bioRxiv, 22 Sep 2026 (preprint)"
[2]: https://zenodo.org/records/22802546 "Endresz et al., cell-level annotations and differential expression data, Zenodo v2, 16 Sep 2026, CC BY 4.0"
[3]: https://github.com/stripathy/scz_celltype_paper "Repository for the September 2026 SST-subtype study and release notes on Zenodo versions"
