# Protocollo prespecificato — abbondanza di Sst_25 nella schizofrenia

**Identificatore:** AADR-SCZ-SST-2026-12-06 v1.0  
**Stato:** congelato prima dell'analisi computazionale; versione e hash saranno registrati nel risultato.  
**Obiettivo:** verificare un'ipotesi focale di composizione cellulare, distinta dal precedente screening di espressione differenziale per gene su tessuto bulk.

## Ipotesi ed esito

Ipotesi primaria: la proporzione di cellule del sottotipo neuronale Sst_25 tra tutte le cellule neuronali valutate è minore nei casi SCZ che nei controlli. L'ipotesi è stata scelta a partire dal preprint del 22/09/2026, che riporta alterazioni di abbondanza nei sottotipi SST degli strati superiori e validazione spaziale per alcuni di essi; il preprint non è trattato come evidenza clinica né come pubblicazione sottoposta a revisione paritaria.

Unità di analisi: donatore, non cellula. Esito per donatore: log-odds empirico di Sst_25 rispetto alle altre cellule neuronali, `log((n_Sst25 + 0,5)/(n_neurônios - n_Sst25 + 0,5))`, usando solo cellule approvate dal controllo di qualità (`qc_pass`) ed etichette cellulari armonizzate della versione v2 del deposito. La coorte spaziale Xenium sarà analizzata separatamente come verifica di modalità, non combinata con lo snRNA-seq.

## Modello

In ciascuna delle sette coorti snRNA-seq, adattare una regressione lineare del log-odds in funzione di diagnosi (SCZ rispetto a controllo), età standardizzata e sesso. Età/sesso saranno inclusi quando osservati; la tabella pubblica non include il PMI, pertanto questa rielaborazione non potrà aggiustare per il PMI. Escludere da una regressione aggiustata i donatori privi di diagnosi o delle covariate richieste e registrare i numeri per coorte. Escludere una coorte dalla meta-analisi se manca uno dei gruppi o se vi sono meno di 5 donatori in uno qualsiasi dei gruppi dopo i filtri.

Combinare le stime per coorte in una meta-analisi a effetti casuali REML con test di Hartung–Knapp; mostrare anche ciascun effetto individuale, l'intervallo al 95%, l'eterogeneità e la proporzione di segni negativi. Test primario a due code, α=0,05. Misure secondarie prespecificate: (i) log-odds per la somma dei quattro sottotipi che il preprint riporta con FDR<0,05 (Sst_2, Sst_3, Sst_22, Sst_25), meta-analizzato allo stesso modo; (ii) stime per ciascuno dei quattro sottotipi, con BH all'interno di questa famiglia di quattro. La verifica Xenium di Sst_25 è descrittiva/stima separata.

## Provenienza e limiti

Fonte primaria: `cell_metadata.parquet`, versione v2, DOI 10.5281/zenodo.22802546, deposito aperto con licenza CC BY 4.0. L'articolo/preprint di origine riunisce sette insiemi snRNA-seq e uno Xenium; la rianalisi usa le annotazioni e i campioni pubblicati da quel gruppo. Pertanto, il calcolo è una rianalisi verificabile degli stessi donatori/insiemi di dati, non una replicazione indipendente. Nel file di metadati non vi sono conteggi genici grezzi, e la proporzione di nuclei catturati non equivale direttamente al conteggio istologico di cellule in vivo. I risultati sono solo per ricerca/studio, non medici o clinici.

Fonti registrate il 06/12/2026:

- Preprint: https://www.biorxiv.org/content/10.64898/2026.09.18.752621v1.full.pdf

- Dati v2 (CC BY 4.0): https://zenodo.org/records/22802546

- Codice dell'analisi pubblicata: https://github.com/stripathy/scz_celltype_paper
