# Protocol preespecificat — abundància de Sst_25 en esquizofrènia

**Identificador:** AADR-SCZ-SST-2026-12-06 v1.0  
**Estat:** congelat abans de l'anàlisi computacional; la versió i el hash es registraran en el resultat.  
**Objectiu:** provar una hipòtesi focal de composició cel·lular, diferent del cribratge anterior d'expressió diferencial per gen en teixit bulk.

## Hipòtesi i desenllaç

Hipòtesi primària: la proporció de cèl·lules del subtipus neuronal Sst_25 entre totes les cèl·lules neuronals avaluades és menor en casos SCZ que en controls. La hipòtesi es va triar a partir del preprint del 22/09/2026, que informa de canvis d'abundància en subtipus SST de capes superiors i validació espacial per a alguns d'ells; el preprint no es tracta com a evidència clínica ni com a publicació revisada per parells.

Unitat d'anàlisi: donant, no cèl·lula. Desenllaç per donant: log-odds empírica de Sst_25 enfront d'altres cèl·lules neuronals, `log((n_Sst25 + 0,5)/(n_neurônios - n_Sst25 + 0,5))`, utilitzant només cèl·lules aprovades pel control de qualitat (`qc_pass`) i etiquetes cel·lulars harmonitzades de la versió v2 del dipòsit. La cohort espacial Xenium s'analitzarà per separat com a comprovació de modalitat, no combinada amb snRNA-seq.

## Model

En cadascuna de les set cohorts snRNA-seq, ajustar una regressió lineal del log-odds segons el diagnòstic (SCZ enfront de control), l'edat estandarditzada i el sexe. L'edat/el sexe s'inclouran quan s'observin; la taula pública no inclou PMI, per tant aquest reprocessament no podrà ajustar PMI. Excloure d'una regressió ajustada els donants sense diagnòstic o covariables requerides i registrar els nombres per cohort. Excloure una cohort de la metaanàlisi si falta un dels grups o si hi ha menys de 5 donants en qualsevol grup després dels filtres.

Combinar les estimacions per cohort en una metaanàlisi d'efectes aleatoris REML amb la prova de Hartung–Knapp; mostrar també cada efecte individual, interval del 95%, heterogeneïtat i proporció de signes negatius. Prova primària bilateral, α=0,05. Mesures secundàries preespecificades: (i) log-odds per a la suma dels quatre subtipus que el preprint informa amb FDR<0,05 (Sst_2, Sst_3, Sst_22, Sst_25), metaanalitzada de la mateixa manera; (ii) estimacions per a cadascun dels quatre subtipus, amb BH dins d'aquesta família de quatre. La comprovació Xenium de Sst_25 és descriptiva/estimació separada.

## Procedència i límits

Font primària: `cell_metadata.parquet`, versió v2, DOI 10.5281/zenodo.22802546, dipòsit obert sota CC BY 4.0. L'article/preprint d'origen reuneix set conjunts snRNA-seq i un de Xenium; la reanàlisi utilitza les anotacions i mostres publicades per aquest grup. Per tant, el càlcul és una reanàlisi auditable dels mateixos donants/conjunts de dades, no una replicació independent. No hi ha recomptes gènics bruts al fitxer de metadades, i la proporció de nuclis capturats no equival directament al recompte histològic de cèl·lules in vivo. Els resultats són només per a recerca/estudi, no mèdics ni clínics.

Fonts registrades el 06/12/2026:
- Preprint: https://www.biorxiv.org/content/10.64898/2026.09.18.752621v1.full.pdf
- Dades v2 (CC BY 4.0): https://zenodo.org/records/22802546
- Codi de l'anàlisi publicada: https://github.com/stripathy/scz_celltype_paper
