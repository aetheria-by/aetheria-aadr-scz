# AADR/SCZ — Focal validation of SST subtypes

**Languages:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

> **Research and study only.** This repository contains study and research materials. It is not a medical or clinical result. There is no claim of causality, of cell loss, or of absolute cell count.

## What this is

The AADR schizophrenia (SCZ) front kept the broad differential-expression screening in bulk tissue closed — it found no replicable signal below FDR 5% — and proceeds only with a focal validation of SST subtype composition. Decision closed on 6 December 2026 (Sofia).

## Results

- Pre-specified aggregate Sst_2/Sst_3/Sst_22/Sst_25, in seven snRNA-seq cohorts (469 donors: 298 controls and 171 cases): lower relative captured abundance in SCZ, OR 0.76 (95% CI 0.63–0.92; p=0.013). Excluding the two smaller cohorts, the direction persisted: OR 0.77 (0.62–0.96; p=0.030).
- The primary outcome Sst_25 alone was inconclusive in snRNA-seq: OR 0.82 (0.61–1.09; p=0.143). In the separate Xenium sample (24 donors): OR 0.46 (0.28–0.78; p=0.0057) — a cross-modality check within the same data project, not independent external replication.
- Leave-one-cohort-out sensitivity (post-analysis, exploratory, not pre-specified): removing one cohort at a time, ORs ranged from 0.724 to 0.799, always in the same direction. In six of the seven exclusions the 95% CI stayed below 1; excluding Frohlich, OR 0.799 (95% CI 0.635–1.005; p=0.0536). Not independent replication. Details in [results/SST_leave_one_cohort_out_report.en.md](results/SST_leave_one_cohort_out_report.en.md).
- Limits: the proportion of captured cells is not equivalent to a histological count; 63 of 469 snRNA-seq donors (13.4%) had no Sst_25 cells captured; PMI was not available for adjustment; the reanalysis uses the same donor sets as the September 2026 preprint, still without peer review. The recommended continuation is a focal validation in independent donors, with PMI and an orthogonal measure of composition.

Details, limits and provenance in the decision report: [DECISION_SST_focus_2026-12-06.en.md](DECISION_SST_focus_2026-12-06.en.md).

## Main contents

| Material | Editable source | PDF |
|---|---|---|
| Decision report | [DECISION_SST_focus_2026-12-06.en.md](DECISION_SST_focus_2026-12-06.en.md) | [PDF](DECISION_SST_focus_2026-12-06.en.pdf) |
| Pre-specified protocol v1.0 | [protocols/SCZ_SST_abundance_v1.0.en.md](protocols/SCZ_SST_abundance_v1.0.en.md) | [PDF](protocols/SCZ_SST_abundance_v1.0.en.pdf) |
| Leave-one-cohort-out sensitivity | [results/SST_leave_one_cohort_out_report.en.md](results/SST_leave_one_cohort_out_report.en.md) | [PDF](results/SST_leave_one_cohort_out_report.en.pdf) |

## Provenance

- Cell metadata v2: Zenodo, DOI 10.5281/zenodo.22802546, https://zenodo.org/records/22802546, CC BY 4.0. The parquet file (53,610,605 bytes, MD5 `4e72994e55a2e28a1fe189e0652fa826`) **is not in this repository**; download it from Zenodo (see `data/`).
- Hypothesis motivated by the Endresz et al. preprint, September 2026, https://pmc.ncbi.nlm.nih.gov/articles/PMC13622044/ — cite as a preprint, not as a peer-reviewed article; CC BY 4.0.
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

## Licence and use

The original Aetheria texts and code in this repository are in the public domain, belong to no one, offered to all, for professional, scientific, academic or curiosity use, with nothing to fear as regards copyright or legal proceedings. There is no owner, no licence to ask for. What was made was made to be used.

Third-party sources follow their own licences, with mandatory attribution: Zenodo cell metadata v2 (CC BY 4.0) and the Endresz et al. preprint (CC BY 4.0). Nothing here is a medical or clinical result.

## Publication notes

- Files published as received by email from Sofia on 06/12/2026, except for the link corrections below. None of the scientific content was altered.
- The image in the decision report pointed to a temporary signed URL of a private CDN; it was pointed to the local file `results/SST_relative_abundance_forest.png`.
- The absolute paths of the working environment (`/workspace/aadr_scz_2026-12-06/...`) were made relative to the repository.
- The SHA-256 manifest (`MANIFEST_SHA256_2026-12-06.txt`) was published as received. Note: the hash it records for `DECISION_SST_focus_2026-12-06.md` (`6640429b…`) does not match the file received by email (`7f1861b0…`) nor the published version with the link corrections above (SHA-256 `a40a039100114bcbb3a89baf242e47a2926782789f835814d59b9e824be16b24`). The other 10 files match the manifest exactly.
- Not included in this repository: `results/SST_donor_level_counts.csv` (donor-level counts were not resent) and `NOTES_sources_and_results.md` (bulk expression screening report, referenced in the decision report, not sent). The parquet `data/cell_metadata_zenodo_22802546.parquet` (53.6 MB) is public on Zenodo and was not copied here.
- Leave-one-cohort-out sensitivity received by email from Sofia on 06/12/2026 (12:01): report, CSV, JSON and code published in `results/` and `code/`. The other 3 attachments (`analyze_SST_abundance.py`, `SST_snRNA_cohort_effects.csv`, `SST_abundance_analysis_summary.json`) are byte-identical to the files already published and were not resent. The sensitivity JSON was published as received, with the absolute working-environment path (`/workspace/aadr_scz_2026-12-06/...`), as already happens in the published `SST_abundance_analysis_summary.json`.
