# Sensibilitat leave-one-cohort-out — desenllaç agregat SST

**Estat:** comprovació exploratòria post-anàlisi; no preespecificada i no és replicació independent.

## Resultat principal

Per al desenllaç agregat `four` — suma de Sst_2, Sst_3, Sst_22 i Sst_25 — l'estimació es va mantenir en la direcció negativa en les set anàlisis, cadascuna eliminant una cohort. Les OR van variar de **0,724 a 0,799**. En sis de les set exclusions, l'IC95% es va mantenir per sota d'1; en excloure Frohlich, l'IC va creuar per poc el nul (**OR 0,799; IC95% 0,635–1,005; p=0,0536**).

| Cohort exclosa | OR REML-mKH | IC95% de l'OR | p bilateral | τ² REML |
|---|---:|---:|---:|---:|
| Batiuk | 0,766 | 0,626–0,937 | 0,0192 | 0,000000 |
| Frohlich | 0,799 | 0,635–1,005 | 0,0536 | 0,000000 |
| HBCC | 0,730 | 0,567–0,942 | 0,0246 | 0,003232 |
| MSSM1 | 0,777 | 0,634–0,954 | 0,0248 | 0,000000 |
| MSSM2 | 0,724 | 0,575–0,913 | 0,0157 | 0,000000 |
| McLean | 0,763 | 0,612–0,950 | 0,0250 | 0,000875 |
| Multiome | 0,765 | 0,625–0,938 | 0,0196 | 0,000000 |

Com a verificació, l'execució amb les set cohorts va reproduir la metaanàlisi original del mateix desenllaç: **OR=0,7623; IC95% 0,6298–0,9227; p=0,01317**.

## Interpretació i límits

La direcció del senyal és estable davant l'eliminació individual de cohorts, sense inversions. La significació segons el llindar convencional de 0,05 no és totalment estable: en retirar Frohlich, la p passa a 0,0536 i l'IC inclou 1. Això indica una sensibilitat moderada de la inferència dicotòmica, no una inversió de l'efecte. L'anàlisi continua basada en les mateixes set cohorts i en els mateixos donants del conjunt d'origen; no constitueix una validació independent.

Es van reutilitzar les estimacions per cohort ja calculades a nivell del donant, amb el mateix model original ajustat per diagnòstic, edat estandarditzada i sexe, errors estàndard HC3, REML i Hartung–Knapp modificat. El PMI no estava disponible en les metadades v2 i no es va ajustar. El resultat descriu **abundància relativa capturada en el dataset**, no un recompte histològic de cèl·lules in vivo. Amb només set cohorts, la metaanàlisi i les exclusions continuen sent imprecises i hereten limitacions de disseny, mesura i anotació del conjunt de dades.

La comprovació va utilitzar només el fitxer agregat d'efectes per cohort, sense reobrir ni alterar el dataset públic, i no exposa identificadors ni valors individuals. La proveniència del dataset registrada en l'anàlisi original és Zenodo v2, DOI [10.5281/zenodo.22802546](https://doi.org/10.5281/zenodo.22802546), llicència CC BY 4.0. Ús per a recerca/estudi; no són resultats mèdics.

## Fitxers reproduïbles

- Codi: `code/sensitivity_SST_leave_one_cohort_out.py`
- Taula numèrica completa: `results/SST_leave_one_cohort_out.csv`
- Resum en JSON, amb hashes i metadades: `results/SST_leave_one_cohort_out_summary.json`
