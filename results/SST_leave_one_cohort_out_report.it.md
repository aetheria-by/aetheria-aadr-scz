# Sensibilità leave-one-cohort-out — esito aggregato SST

**Stato:** controllo esplorativo post-analisi; non pre-specificato e non è una replicazione indipendente.

## Risultato principale

Per l'esito aggregato `four` — somma di Sst_2, Sst_3, Sst_22 e Sst_25 — la stima è rimasta in direzione negativa in tutte e sette le analisi, ciascuna rimuovendo una coorte. Gli OR sono variati da **0,724 a 0,799**. In sei delle sette esclusioni, l'IC95% è rimasto al di sotto di 1; escludendo Frohlich, l'IC ha attraversato di poco il nullo (**OR 0,799; IC95% 0,635–1,005; p=0,0536**).

| Coorte esclusa | OR REML-mKH | IC95% dell'OR | p bilaterale | τ² REML |
|---|---:|---:|---:|---:|
| Batiuk | 0,766 | 0,626–0,937 | 0,0192 | 0,000000 |
| Frohlich | 0,799 | 0,635–1,005 | 0,0536 | 0,000000 |
| HBCC | 0,730 | 0,567–0,942 | 0,0246 | 0,003232 |
| MSSM1 | 0,777 | 0,634–0,954 | 0,0248 | 0,000000 |
| MSSM2 | 0,724 | 0,575–0,913 | 0,0157 | 0,000000 |
| McLean | 0,763 | 0,612–0,950 | 0,0250 | 0,000875 |
| Multiome | 0,765 | 0,625–0,938 | 0,0196 | 0,000000 |

Come verifica, l'esecuzione con le sette coorti ha riprodotto la meta-analisi originale dello stesso esito: **OR=0,7623; IC95% 0,6298–0,9227; p=0,01317**.

## Interpretazione e limiti

La direzione del segnale è stabile alla rimozione individuale delle coorti, senza inversioni. La significatività alla soglia convenzionale di 0,05 non è del tutto stabile: rimuovendo Frohlich, il p passa a 0,0536 e l'IC include 1. Ciò indica una sensibilità moderata dell'inferenza dicotomica, non un'inversione dell'effetto. L'analisi continua a basarsi sulle stesse sette coorti e sugli stessi donatori dell'insieme di origine; non costituisce una validazione indipendente.

Sono state riutilizzate le stime per coorte già calcolate a livello del donatore, con lo stesso modello originale aggiustato per diagnosi, età standardizzata e sesso, errori standard HC3, REML e Hartung–Knapp modificato. Il PMI non era disponibile nei metadati v2 e non è stato aggiustato. Il risultato descrive **l'abbondanza relativa catturata nel dataset**, non il conteggio istologico delle cellule in vivo. Con sole sette coorti, la meta-analisi e le esclusioni rimangono imprecise ed ereditano limitazioni di disegno, misurazione e annotazione dell'insieme di dati.

Il controllo ha utilizzato soltanto il file aggregato degli effetti per coorte, senza riaprire o modificare il dataset pubblico, e non espone identificatori né valori individuali. La provenienza del dataset registrata nell'analisi originale è Zenodo v2, DOI [10.5281/zenodo.22802546](https://doi.org/10.5281/zenodo.22802546), licenza CC BY 4.0. Uso per ricerca/studio; non sono risultati medici.

## File riproducibili

- Codice: `code/sensitivity_SST_leave_one_cohort_out.py`
- Tabella numerica completa: `results/SST_leave_one_cohort_out.csv`
- Sommario in JSON, con hash e metadati: `results/SST_leave_one_cohort_out_summary.json`
