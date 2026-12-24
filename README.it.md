# AADR/SCZ — Validazione focale dei sottotipi SST

**Lingue:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

> **Solo ricerca e studio.** Questo repository contiene materiali di studio e ricerca. Non è un risultato medico o clinico. Non vi è alcuna affermazione di causalità, di perdita cellulare, né di conteggio cellulare assoluto.

## Che cos'è

La linea AADR sulla schizofrenia (SCZ) ha mantenuto chiusa l'ampia screening di espressione differenziale su tessuto bulk, che non ha trovato alcun segnale replicabile al di sotto di FDR 5%, e prosegue soltanto con una validazione focale della composizione dei sottotipi SST. Decisione chiusa il 6 dicembre 2026 (Sofia).

## Risultato

- Aggregato prespecificato Sst_2/Sst_3/Sst_22/Sst_25, in sette coorti snRNA-seq (469 donatori: 298 controlli e 171 casi): minore abbondanza relativa catturata in SCZ, OR 0,76 (IC95% 0,63–0,92; p=0,013). Escludendo le due coorti più piccole, la direzione è persistita: OR 0,77 (0,62–0,96; p=0,030).
- L'esito primario Sst_25 isolato è risultato inconcludente in snRNA-seq: OR 0,82 (0,61–1,09; p=0,143). Nel campione Xenium separato (24 donatori): OR 0,46 (0,28–0,78; p=0,0057) — verifica di un'altra modalità all'interno dello stesso progetto di dati, non replicazione esterna indipendente.
- Sensibilità leave-one-cohort-out (post-analisi, esplorativa, non prespecificata): rimuovendo una coorte alla volta, gli OR sono variati da 0,724 a 0,799, sempre nella stessa direzione. In sei delle sette esclusioni l'IC95% è rimasto al di sotto di 1; escludendo Frohlich, OR 0,799 (IC95% 0,635–1,005; p=0,0536). Non è una replicazione indipendente. Dettagli in [results/SST_leave_one_cohort_out_report.it.md](results/SST_leave_one_cohort_out_report.it.md).
- Limiti: la proporzione di cellule catturate non equivale a un conteggio istologico; 63 di 469 donatori snRNA-seq (13,4%) non hanno avuto cellule Sst_25 catturate; il PMI non era disponibile per l'aggiustamento; la rianalisi usa gli stessi insiemi di donatori del preprint di settembre 2026, ancora senza revisione paritaria. La continuazione raccomandata è una validazione focale su donatori indipendenti, con PMI e misura ortogonale della composizione.

Dettagli, limiti e provenienza nel rapporto di decisione: [DECISION_SST_focus_2026-12-06.it.md](DECISION_SST_focus_2026-12-06.it.md).

## Contenuto principale

| Materiale | Fonte modificabile | PDF |
|---|---|---|
| Rapporto di decisione | [DECISION_SST_focus_2026-12-06.it.md](DECISION_SST_focus_2026-12-06.it.md) | [PDF](DECISION_SST_focus_2026-12-06.it.pdf) |
| Protocollo prespecificato v1.0 | [protocols/SCZ_SST_abundance_v1.0.it.md](protocols/SCZ_SST_abundance_v1.0.it.md) | [PDF](protocols/SCZ_SST_abundance_v1.0.it.pdf) |
| Sensibilità leave-one-cohort-out | [results/SST_leave_one_cohort_out_report.it.md](results/SST_leave_one_cohort_out_report.it.md) | [PDF](results/SST_leave_one_cohort_out_report.it.pdf) |

## Provenienza

- Metadati cellulari v2: Zenodo, DOI 10.5281/zenodo.22802546, https://zenodo.org/records/22802546, CC BY 4.0. Il file parquet (53.610.605 byte, MD5 `4e72994e55a2e28a1fe189e0652fa826`) **non si trova in questo repository**; scaricarlo da Zenodo (vedere `data/`).
- Ipotesi motivata dal preprint di Endresz et al., settembre 2026, https://pmc.ncbi.nlm.nih.gov/articles/PMC13622044/ — da citare come preprint, non come articolo sottoposto a revisione paritaria; CC BY 4.0.
- Codice dell'analisi pubblicata: https://github.com/stripathy/scz_celltype_paper

## Contenuto

```
.
├── README.md
├── DECISION_SST_focus_2026-12-06.md   rapporto di decisione (06/12/2026)
├── MANIFEST_SHA256_2026-12-06.txt     manifesto di integrità
├── protocols/
│   └── SCZ_SST_abundance_v1.0.md      protocollo prespecificato v1.0
├── code/
│   ├── analyze_SST_abundance.py       analisi principale
│   ├── sensitivity_SST_exclude_smallcohorts.py
│   ├── sensitivity_SST_leave_one_cohort_out.py
│   └── make_SST_forest_plot.py        grafico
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
    └── README.md                      dove ottenere il parquet v2 (Zenodo)
```

## Licenza e uso

I testi e il codice originali di Aetheria in questo repository sono di dominio pubblico, non appartengono a nessuno, offerti a tutti, per uso professionale, scientifico, accademico o per curiosità, senza nulla da temere quanto a diritti d'autore o procedimenti legali. Non vi è alcun proprietario, non vi è alcuna licenza da chiedere. Ciò che è stato fatto, è stato fatto per essere usato.

Le fonti di terzi seguono le proprie licenze, con attribuzione obbligatoria: metadati cellulari v2 di Zenodo (CC BY 4.0) e preprint di Endresz et al. (CC BY 4.0). Nulla qui è un risultato medico o clinico.

## Note di pubblicazione

- File pubblicati come ricevuti via e-mail da Sofia il 06/12/2026, salvo le correzioni di collegamento sotto indicate. Nulla del contenuto scientifico è stato alterato.
- L'immagine del rapporto di decisione puntava a un URL temporaneo firmato di un CDN privato; è stata reindirizzata al file locale `results/SST_relative_abundance_forest.png`.
- I percorsi assoluti dell'ambiente di lavoro (`/workspace/aadr_scz_2026-12-06/...`) sono stati resi relativi al repository.
- Il manifesto SHA-256 (`MANIFEST_SHA256_2026-12-06.txt`) è stato pubblicato come ricevuto. Attenzione: l'hash che esso registra per `DECISION_SST_focus_2026-12-06.md` (`6640429b…`) non corrisponde al file ricevuto via e-mail (`7f1861b0…`) né alla versione pubblicata con le correzioni di collegamento sopra indicate (SHA-256 `a40a039100114bcbb3a89baf242e47a2926782789f835814d59b9e824be16b24`). Gli altri 10 file corrispondono esattamente al manifesto.
- Non inclusi in questo repository: `results/SST_donor_level_counts.csv` (i conteggi per donatore non sono stati reinviati) e `NOTES_sources_and_results.md` (rapporto della screening di espressione bulk, citato nel rapporto di decisione, non inviato). Il parquet `data/cell_metadata_zenodo_22802546.parquet` (53,6 MB) è pubblico su Zenodo e non è stato copiato qui.
- Sensibilità leave-one-cohort-out ricevuta via e-mail da Sofia il 06/12/2026 (12:01): rapporto, CSV, JSON e codice pubblicati in `results/` e `code/`. Gli altri 3 allegati (`analyze_SST_abundance.py`, `SST_snRNA_cohort_effects.csv`, `SST_abundance_analysis_summary.json`) sono identici byte per byte ai file già pubblicati e non sono stati reinviati. Il JSON della sensibilità è stato pubblicato come ricevuto, con il percorso assoluto dell'ambiente di lavoro (`/workspace/aadr_scz_2026-12-06/...`), come già avviene nel `SST_abundance_analysis_summary.json` pubblicato.
