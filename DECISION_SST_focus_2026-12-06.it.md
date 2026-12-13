# Decisione: proseguire solo con una linea focale di sottotipi SST

**Decisione del 6 dicembre 2026: proseguire con una fase focale di validazione dei sottotipi di interneuroni SST; mantenere chiuso lo screening ampio di espressione per gene su tessuto bulk.** La nuova linea è distinta: misura la proporzione di tipi cellulari identificati in dati a nucleo singolo, invece di cercare geni espressi in modo differenziale nel tessuto aggregato. Il segnale aggregato giustifica un ulteriore test focalizzato, ma non conferma perdita cellulare né un riscontro clinico.

## Che cosa ha trovato la rianalisi

Ho rianalizzato metadati cellulari pubblici di sette coorti snRNA-seq (469 donatori: 298 controlli e 171 casi) e un insieme Xenium separato (24 donatori: 12 per gruppo). Il test primario prespecificato è stato la proporzione del sottotipo Sst_25 tra le cellule neuronali approvate dal controllo di qualità, con regressione per donatore aggiustata per età e sesso e meta-analisi per coorte. I quattro sottotipi SST evidenziati dalla fonte (Sst_2, Sst_3, Sst_22 e Sst_25), sommati in un esito secondario, hanno mostrato minore abbondanza relativa in SCZ in tutte e sette le coorti: OR 0,76 (IC95% 0,63–0,92; p=0,013). Escludendo le due coorti più piccole, la direzione è persistita nelle cinque restanti: OR 0,77 (0,62–0,96; p=0,030). Questi effetti si riferiscono alla proporzione di cellule catturate, non a conteggi istologici.

L'obiettivo primario, Sst_25 da solo, è risultato meno conclusivo nella meta-analisi snRNA-seq: OR 0,82 (0,61–1,09; p=0,143), con direzione negativa in sei coorti su sette. Nell'analisi di sensibilità senza le due più piccole, l'intervallo ha incluso anche l'assenza di differenza (OR 0,83; 0,59–1,16; p=0,198). Nei quattro test individuali, Sst_2 e Sst_3 hanno avuto valori p nominali inferiori a 0,05, ma nessuno dei quattro ha superato il BH-FDR del 5% in questa rianalisi (q=0,062 per Sst_2/Sst_3; q=0,152 per Sst_22/Sst_25).

Nel campione Xenium analizzato separatamente, Sst_25 ha presentato una minore proporzione relativa in SCZ: OR 0,46 (IC95% 0,28–0,78; p=0,0057). È una verifica con un'altra modalità all'interno dello stesso progetto di dati, non una replicazione esterna indipendente della pubblicazione di origine.

![Effetti per coorte e meta-analisi per Sst_25 e l'aggregato di quattro sottotipi](results/SST_relative_abundance_forest.png)

## Perché la decisione è limitata

Il risultato sostiene il proseguimento **solo** dell'ipotesi di composizione cellulare nei sottotipi SST. Il sottotipo primario Sst_25 non ha raggiunto la significatività nella meta-analisi snRNA-seq. Inoltre, 63 donatori snRNA-seq su 469 (13,4%) non hanno avuto alcuna cellula Sst_25 catturata dopo il filtro di qualità; ciò rende la stima di questo sottotipo raro sensibile al campionamento. Anche la classificazione dei sottotipi è meno affidabile per alcuni tipi nel pannello Xenium: la fonte riporta un F1 di 0,81 per Sst_25, ma 0,45 per Sst_22 e 0,44 per Sst_20 [1].

La tabella pubblica v2 non rende disponibile il PMI, perciò la rianalisi non lo ha aggiustato. Una proporzione minore nei nuclei catturati può riflettere differenze di cattura, campionamento o classificazione e non dimostra, da sola, una riduzione del numero assoluto di neuroni. I metadati rilasciati provengono dagli stessi insiemi di donatori usati nel preprint; pertanto, sebbene il calcolo per donatore e il modello costituiscano una nuova rianalisi computazionale, non costituiscono una replicazione indipendente. La fonte del 22 settembre 2026 è un preprint non ancora sottoposto a revisione paritaria [1].

Il prossimo criterio di continuazione deve essere una validazione focale su donatori indipendenti, con identificazione dei sottotipi SST, metadati sul PMI e una misura ortogonale della composizione cellulare. Non raccomando di riaprire la ricerca ampia di geni in bulk. Lo screening precedente resta interrotto, come da [rapporto dello screening di espressione bulk](./NOTES_sources_and_results.md).

## Provenienza e file

L'analisi ha usato `cell_metadata.parquet` v2 di Zenodo, rilasciato il 16/09/2026 con licenza CC BY 4.0 [2]. Ho scelto la v2 perché il repository del progetto informa che la v1 aveva incongruenze di etichetta tra i file [3]. Il file ricevuto (53.610.605 byte) aveva MD5 `4e72994e55a2e28a1fe189e0652fa826`, identico al checksum pubblicato. Il protocollo è stato congelato prima dell'analisi; il suo SHA-256 è `ad0fc7cabc56b18a8c74aec80a226dcd8fe8961244ebfeb03a1124d6c7721043`.

- Protocollo v1.0: [SCZ_SST_abundance_v1.0.md](protocols/SCZ_SST_abundance_v1.0.md).

- Codice principale: [analyze_SST_abundance.py](code/analyze_SST_abundance.py); sensibilità esplorativa post-analisi: [sensitivity_SST_exclude_smallcohorts.py](code/sensitivity_SST_exclude_smallcohorts.py); grafico: [make_SST_forest_plot.py](code/make_SST_forest_plot.py).

- Risultati: [riepilogo JSON](results/SST_abundance_analysis_summary.json), [effetti per coorte snRNA-seq](results/SST_snRNA_cohort_effects.csv), [effetti Xenium](results/SST_Xenium_effects.csv), [conteggi per donatore](results/SST_donor_level_counts.csv), [sensibilità senza le due coorti più piccole](results/SST_large_cohorts_sensitivity.json) e [grafico forest plot](results/SST_relative_abundance_forest.png).

- Dipendenze eseguite: Python 3.12.3, pandas 2.3.3, pyarrow 22.0.0, statsmodels 0.15.0 e SciPy 1.18.1. Il test è solo per ricerca/studio, non un risultato medico o clinico.

**Nota sull'ambito temporale:** durante la verifica esplorativa iniziale sono state aperte due pagine di articoli anteriori a settembre 2026. I loro contenuti non sono stati usati nell'ipotesi, nell'analisi né nella conclusione di questo rapporto. Le fonti bibliografiche sostanziali qui sotto sono il preprint di settembre 2026 e il deposito di dati v2 rilasciato in quel mese.

## Riferimenti

[1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13622044/ "Endresz et al., Selective depletion of upper-layer somatostatin interneuron subtypes in schizophrenia, bioRxiv, 22 Sep 2026 (preprint)"

[2]: https://zenodo.org/records/22802546 "Endresz et al., cell-level annotations and differential expression data, Zenodo v2, 16 Sep 2026, CC BY 4.0"

[3]: https://github.com/stripathy/scz_celltype_paper "Repository for the September 2026 SST-subtype study and release notes on Zenodo versions"
