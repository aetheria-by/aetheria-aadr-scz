# AADR/SCZ — Validació focal de subtipus SST

**Idiomes:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

> **Només recerca i estudi.** Aquest repositori conté materials d'estudi i recerca. No és un resultat mèdic ni clínic. No hi ha cap afirmació de causalitat, de pèrdua cel·lular ni de recompte cel·lular absolut.

## Què és

El front AADR d'esquizofrènia (SCZ) ha mantingut tancat el cribratge ampli d'expressió diferencial en teixit bulk, que no va trobar cap senyal replicable per sota de FDR 5%, i continua només amb una validació focal de composició de subtipus SST. Decisió tancada el 6 de desembre de 2026 (Sofia).

## Resultat

- Agregat preespecificat Sst_2/Sst_3/Sst_22/Sst_25, en set cohorts snRNA-seq (469 donants: 298 controls i 171 casos): menor abundància relativa capturada en SCZ, OR 0,76 (IC95% 0,63–0,92; p=0,013). Excloent les dues cohorts més petites, la direcció va persistir: OR 0,77 (0,62–0,96; p=0,030).
- El desenllaç primari Sst_25 aïllat va ser no concloent en snRNA-seq: OR 0,82 (0,61–1,09; p=0,143). A la mostra Xenium separada (24 donants): OR 0,46 (0,28–0,78; p=0,0057) — verificació d'una altra modalitat dins del mateix projecte de dades, no replicació externa independent.
- Sensibilitat leave-one-cohort-out (postanàlisi, exploratòria, no preespecificada): en excloure una cohort cada vegada, les OR van variar de 0,724 a 0,799, sempre en la mateixa direcció. En sis de les set exclusions l'IC95% va quedar per sota d'1; en excloure Frohlich, OR 0,799 (IC95% 0,635–1,005; p=0,0536). No és replicació independent. Detalls a [results/SST_leave_one_cohort_out_report.ca.md](results/SST_leave_one_cohort_out_report.ca.md).
- Límits: la proporció de cèl·lules capturades no equival a un recompte histològic; 63 de 469 donants snRNA-seq (13,4%) no van tenir cèl·lules Sst_25 capturades; el PMI no estava disponible per a l'ajust; la reanàlisi utilitza els mateixos conjunts de donants del pre-print de setembre de 2026, encara sense revisió per parells. La continuïtat recomanada és una validació focal en donants independents, amb PMI i mesura ortogonal de composició.

Detalls, límits i proveniència a l'informe de decisió: [DECISION_SST_focus_2026-12-06.md](DECISION_SST_focus_2026-12-06.md).

## Contingut principal

| Material | Font editable | PDF |
|---|---|---|
| Informe de decisió | [DECISION_SST_focus_2026-12-06.ca.md](DECISION_SST_focus_2026-12-06.ca.md) | [PDF](DECISION_SST_focus_2026-12-06.ca.pdf) |
| Protocol preespecificat v1.0 | [protocols/SCZ_SST_abundance_v1.0.ca.md](protocols/SCZ_SST_abundance_v1.0.ca.md) | [PDF](protocols/SCZ_SST_abundance_v1.0.ca.pdf) |
| Sensibilitat leave-one-cohort-out | [results/SST_leave_one_cohort_out_report.ca.md](results/SST_leave_one_cohort_out_report.ca.md) | [PDF](results/SST_leave_one_cohort_out_report.ca.pdf) |

## Provenança

- Metadades cel·lulars v2: Zenodo, DOI 10.5281/zenodo.22802546, https://zenodo.org/records/22802546, CC BY 4.0. El fitxer parquet (53.610.605 bytes, MD5 `4e72994e55a2e28a1fe189e0652fa826`) **no és en aquest repositori**; descarregueu-lo a Zenodo (vegeu `data/`).
- Hipòtesi motivada pel pre-print d'Endresz et al., setembre de 2026, https://pmc.ncbi.nlm.nih.gov/articles/PMC13622044/ — citeu-lo com a pre-print, no com a article revisat per parells; CC BY 4.0.
- Codi de l'anàlisi publicada: https://github.com/stripathy/scz_celltype_paper

## Contingut

```
.
├── README.md
├── DECISION_SST_focus_2026-12-06.md   informe de decisió (06/12/2026)
├── MANIFEST_SHA256_2026-12-06.txt     manifest d'integritat
├── protocols/
│   └── SCZ_SST_abundance_v1.0.md      protocol preespecificat v1.0
├── code/
│   ├── analyze_SST_abundance.py       anàlisi principal
│   ├── sensitivity_SST_exclude_smallcohorts.py
│   ├── sensitivity_SST_leave_one_cohort_out.py
│   └── make_SST_forest_plot.py        gràfic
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
    └── README.md                      on obtenir el parquet v2 (Zenodo)
```

## Llicència i ús

Els textos i el codi originals d'Aetheria en aquest repositori són de domini públic, no pertanyen a ningú, oferts a tothom, per a ús professional, científic, acadèmic o per curiositat, sense res a témer pel que fa a drets d'autor o processos legals. No hi ha amo, no hi ha llicència a demanar. El que es va fer, es va fer per ser usat.

Les fonts de tercers segueixen les seves pròpies llicències, amb atribució obligatòria: metadades cel·lulars v2 de Zenodo (CC BY 4.0) i pre-print d'Endresz et al. (CC BY 4.0). Res d'aquí és un resultat mèdic o clínic.

## Notes de publicació

- Fitxers publicats tal com es van rebre per correu electrònic de la Sofia el 06/12/2026, llevat de les correccions d'enllaç de sota. Res del contingut científic no s'ha alterat.
- La imatge de l'informe de decisió apuntava a una URL temporal signada d'un CDN privat; s'ha apuntat al fitxer local `results/SST_relative_abundance_forest.png`.
- Els camins absoluts de l'entorn de treball (`/workspace/aadr_scz_2026-12-06/...`) s'han fet relatius al repositori.
- El manifest SHA-256 (`MANIFEST_SHA256_2026-12-06.txt`) s'ha publicat tal com es va rebre. Atenció: el hash que registra per a `DECISION_SST_focus_2026-12-06.md` (`6640429b…`) no correspon al fitxer rebut per correu electrònic (`7f1861b0…`) ni a la versió publicada amb les correccions d'enllaç de dalt (SHA-256 `a40a039100114bcbb3a89baf242e47a2926782789f835814d59b9e824be16b24`). Els altres 10 fitxers concorden exactament amb el manifest.
- No inclosos en aquest repositori: `results/SST_donor_level_counts.csv` (els recomptes per donant no es van reenviar) i `NOTES_sources_and_results.md` (informe del cribratge d'expressió bulk, referenciat a l'informe de decisió, no enviat). El parquet `data/cell_metadata_zenodo_22802546.parquet` (53,6 MB) és públic a Zenodo i no s'ha copiat aquí.
- Sensibilitat leave-one-cohort-out rebuda per correu electrònic de la Sofia el 06/12/2026 (12:01): informe, CSV, JSON i codi publicats a `results/` i `code/`. Els altres 3 annexos (`analyze_SST_abundance.py`, `SST_snRNA_cohort_effects.csv`, `SST_abundance_analysis_summary.json`) són idèntics byte a byte als fitxers ja publicats i no s'han reenviat. El JSON de sensibilitat s'ha publicat tal com es va rebre, amb el camí absolut de l'entorn de treball (`/workspace/aadr_scz_2026-12-06/...`), com ja passa al `SST_abundance_analysis_summary.json` publicat.
