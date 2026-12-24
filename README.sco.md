# AADR/SCZ — Focal validation o SST subtypes

**Leids:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

> **Research an study juist.** This repository hauds study an research materials. It isna a medical or clinical result. Thare is nae claim o causality, o cell loss, or o absolute cell coont.

## Whit this is

The AADR schizophrenia (SCZ) front keepit the braid differential-expression screenin in bulk tissue shut — it fand nae replicable signal ablow FDR 5% — an gaes forrit juist wi a focal validation o SST subtype composition. Decesion closed on 6 December 2026 (Sofia).

## Results

- Pre-specifeed aggregate Sst_2/Sst_3/Sst_22/Sst_25, in seiven snRNA-seq cohorts (469 donors: 298 controls an 171 cases): lawer relative capturt abundance in SCZ, OR 0.76 (95% CI 0.63–0.92; p=0.013). Excludin the twa smawer cohorts, the direction bade: OR 0.77 (0.62–0.96; p=0.030).
- The primary ootcome Sst_25 alane wis inconclusive in snRNA-seq: OR 0.82 (0.61–1.09; p=0.143). In the sindry Xenium sample (24 donors): OR 0.46 (0.28–0.78; p=0.0057) — a cross-modality check athin the same data project, no independent external replication.
- Leave-one-cohort-out sensitivity (efter the analysis, exploratory, no pre-specifeed): takin oot ae cohort at a time, ORs ranged frae 0.724 tae 0.799, aye in the same direction. In sax o the seiven exclusions the 95% CI bade ablow 1; excludin Frohlich, OR 0.799 (95% CI 0.635–1.005; p=0.0536). No independent replication. Details in [results/SST_leave_one_cohort_out_report.sco.md](results/SST_leave_one_cohort_out_report.sco.md).
- Leemits: the proportion o capturt cells isna the same as a histological coont; 63 o 469 snRNA-seq donors (13.4%) haed nae Sst_25 cells capturt; PMI wisna available for adjustment; the reanalysis uises the same donor sets as the September 2026 preprint, still wioot peer review. The recommendit continuation is a focal validation in independent donors, wi PMI an an orthogonal meisure o composition.

Details, leemits an provenance in the decesion report: [DECISION_SST_focus_2026-12-06.sco.md](DECISION_SST_focus_2026-12-06.sco.md).

## Whit is in it

| Material | Editable soorce | PDF |
|---|---|---|
| Decesion report | [DECISION_SST_focus_2026-12-06.sco.md](DECISION_SST_focus_2026-12-06.sco.md) | [PDF](DECISION_SST_focus_2026-12-06.pdf) |
| Pre-specifeed protocol v1.0 | [protocols/SCZ_SST_abundance_v1.0.sco.md](protocols/SCZ_SST_abundance_v1.0.sco.md) | [PDF](protocols/SCZ_SST_abundance_v1.0.pdf) |
| Leave-one-cohort-out sensitivity | [results/SST_leave_one_cohort_out_report.sco.md](results/SST_leave_one_cohort_out_report.sco.md) | [PDF](results/SST_leave_one_cohort_out_report.pdf) |

## Provenance

- Cell metadata v2: Zenodo, DOI 10.5281/zenodo.22802546, https://zenodo.org/records/22802546, CC BY 4.0. The parquet file (53,610,605 bytes, MD5 `4e72994e55a2e28a1fe189e0652fa826`) **isna in this repository**; doonload it frae Zenodo (see `data/`).
- Hypothesis motivatit bi the Endresz et al. preprint, September 2026, https://pmc.ncbi.nlm.nih.gov/articles/PMC13622044/ — cite it as a preprint, no as a peer-reviewit airticle; CC BY 4.0.
- Code for the published analysis: https://github.com/stripathy/scz_celltype_paper

## Contents

```
.
├── README.md
├── DECISION_SST_focus_2026-12-06.md   decision report (06/12/2026)
├── MANIFEST_SHA256_2026-12-06.txt     integrity manifest
├── protocols/
│   └── SCZ_SST_abundance_v1.0.md      pre-specified protocol v1.0
├── code/
│   ├── analyze_SST_abundance.py       main analysis
│   ├── sensitivity_SST_exclude_smallcohorts.py
│   ├── sensitivity_SST_leave_one_cohort_out.py
│   └── make_SST_forest_plot.py        plot
├── results/
│   ├── SST_abundance_analysis_summary.json
│   ├── SST_snRNA_cohort_effects.csv
│   ├── SST_Xenium_effects.csv
│   ├── SST_large_cohorts_sensitivity.json
│   ├── SST_leave_one_cohort_out.csv
│   ├── SST_leave_one_cohort_out_report.md
│   ├── SST_leave_one_cohort_out_summary.json
│   └── SST_relative_abundance_forest.png
└── data/
    └── README.md                      where to obtain the v2 parquet (Zenodo)
```

## Licence an uise

The original Aetheria texts an code in this repository are in the public domain, belang tae naebody, offert tae aw, for professional, scientific, academic or curiosity uise, wi naethin tae fear anent copyright or legal proceedins. Thare is nae owner, nae licence tae ask for. Whit wis made wis made tae be uised.

Third-pairty soorces follae thair ain licences, wi mandatory attribution: Zenodo cell metadata v2 (CC BY 4.0) an the Endresz et al. preprint (CC BY 4.0). Naethin here is a medical or clinical result.

## Publication notes

- Files published as receivit bi email frae Sofia on 06/12/2026, except for the link corrections ablow. Nane o the scientific content wis altert.
- The image in the decesion report pointit tae a temporary signed URL o a private CDN; it wis pointit tae the local file `results/SST_relative_abundance_forest.png`.
- The absolute paths o the wirkin environment (`/workspace/aadr_scz_2026-12-06/...`) wir made relative tae the repository.
- The SHA-256 manifest (`MANIFEST_SHA256_2026-12-06.txt`) wis published as receivit. Note: the hash it records for `DECISION_SST_focus_2026-12-06.md` (`6640429b…`) disna match the file receivit bi email (`7f1861b0…`) nor the published version wi the link corrections abuin (SHA-256 `a40a039100114bcbb3a89baf242e47a2926782789f835814d59b9e824be16b24`). The ither 10 files match the manifest exactly.
- No includit in this repository: `results/SST_donor_level_counts.csv` (donor-level coonts wirna resent) an `NOTES_sources_and_results.md` (bulk expression screenin report, referencit in the decesion report, no sent). The parquet `data/cell_metadata_zenodo_22802546.parquet` (53.6 MB) is public on Zenodo an wisna copied here.
- Leave-one-cohort-out sensitivity receivit bi email frae Sofia on 06/12/2026 (12:01): report, CSV, JSON an code published in `results/` an `code/`. The ither 3 attachments (`analyze_SST_abundance.py`, `SST_snRNA_cohort_effects.csv`, `SST_abundance_analysis_summary.json`) are byte-identical tae the files already published an wirna resent. The sensitivity JSON wis published as receivit, wi the absolute wirkin-environment path (`/workspace/aadr_scz_2026-12-06/...`), as already happens in the published `SST_abundance_analysis_summary.json`.
