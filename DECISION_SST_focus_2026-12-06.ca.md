# Decisió: continuar només amb una línia focal de subtipus SST

**Decisió del 6 de desembre de 2026: continuar amb una etapa focal de validació de subtipus d'interneurones SST; mantenir tancat el cribratge ampli d'expressió per gen en teixit bulk.** La nova línia és diferent: mesura la proporció de tipus cel·lulars identificats en dades de nucli únic, en lloc de buscar gens diferencialment expressats en el teixit agregat. El senyal agregat justifica una prova més enfocada, però no confirma pèrdua cel·lular ni una troballa clínica.

## Què va trobar la reanàlisi

Vaig reanalitzar metadades cel·lulars públiques de set cohorts de snRNA-seq (469 donants: 298 controls i 171 casos) i un conjunt Xenium separat (24 donants: 12 per grup). La prova primària preespecificada va ser la proporció del subtipus Sst_25 entre cèl·lules neuronals aprovades pel control de qualitat, amb regressió per donant ajustada per edat i sexe i metaanàlisi per cohort. Els quatre subtipus SST destacats per la font (Sst_2, Sst_3, Sst_22 i Sst_25), sumats en un desenllaç secundari, van tenir menor abundància relativa en SCZ en les set cohorts: OR 0,76 (IC95% 0,63–0,92; p=0,013). En excloure les dues cohorts més petites, la direcció va persistir en les cinc restants: OR 0,77 (0,62–0,96; p=0,030). Aquests efectes es refereixen a la proporció de cèl·lules capturades, no a recomptes histològics.

L'objectiu primari, Sst_25 aïllat, va ser menys concloent en la metaanàlisi snRNA-seq: OR 0,82 (0,61–1,09; p=0,143), amb direcció negativa en sis de set cohorts. En la sensibilitat sense les dues més petites, l'interval també va incloure absència de diferència (OR 0,83; 0,59–1,16; p=0,198). En les quatre proves individuals, Sst_2 i Sst_3 van tenir p nominals per sota de 0,05, però cap de les quatre va superar BH-FDR del 5% en aquesta reanàlisi (q=0,062 per a Sst_2/Sst_3; q=0,152 per a Sst_22/Sst_25).

A la mostra Xenium analitzada per separat, Sst_25 va presentar menor proporció relativa en SCZ: OR 0,46 (IC95% 0,28–0,78; p=0,0057). És una verificació d'una altra modalitat dins del mateix projecte de dades, no una replicació externa independent de la publicació d'origen.

![Efectes per cohort i metaanàlisis per a Sst_25 i l'agregat de quatre subtipus](results/SST_relative_abundance_forest.png)

## Per què la decisió és limitada

El resultat dona suport a continuar **només** amb la hipòtesi de composició cel·lular en subtipus SST. El subtipus primari Sst_25 no va assolir significació en la metaanàlisi snRNA-seq. A més, 63 de 469 donants snRNA-seq (13,4%) no van tenir cap cèl·lula Sst_25 capturada després del filtre de qualitat; això fa que l'estimació d'aquest subtipus rar sigui sensible al mostreig. La classificació de subtipus també és menys fiable per a alguns tipus al panell Xenium: la font reporta F1 de 0,81 per a Sst_25, però 0,45 per a Sst_22 i 0,44 per a Sst_20 [1].

La taula pública v2 no disposa de PMI, per això la reanàlisi no el va ajustar. Una proporció menor en nuclis capturats pot reflectir diferències de captura, mostreig o classificació i no demostra, per si sola, una reducció del nombre absolut de neurones. Les metadades alliberades són dels mateixos conjunts de donants utilitzats en el pre-print; per tant, tot i que el càlcul per donant i el model són una reanàlisi computacional nova, no constitueixen una replicació independent. La font del 22 de setembre de 2026 és un pre-print encara no revisat per parells [1].

El proper criteri de continuïtat ha de ser una validació focal en donants independents, amb identificació de subtipus SST, metadades de PMI i una mesura ortogonal de composició cel·lular. No recomano reobrir la cerca àmplia de gens en bulk. El cribratge anterior continua avortat, segons [l'informe del cribratge d'expressió bulk](./NOTES_sources_and_results.md).

## Provenança i fitxers

L'anàlisi va utilitzar `cell_metadata.parquet` v2 de Zenodo, alliberat el 16/09/2026 sota CC BY 4.0 [2]. Vaig triar v2 perquè el repositori del projecte informa que la v1 tenia inconsistències d'etiqueta entre fitxers [3]. El fitxer rebut (53.610.605 bytes) va tenir MD5 `4e72994e55a2e28a1fe189e0652fa826`, idèntic al checksum publicat. El protocol es va congelar abans de l'anàlisi; el seu SHA-256 és `ad0fc7cabc56b18a8c74aec80a226dcd8fe8961244ebfeb03a1124d6c7721043`.

- Protocol v1.0: [SCZ_SST_abundance_v1.0.md](protocols/SCZ_SST_abundance_v1.0.md).
- Codi principal: [analyze_SST_abundance.py](code/analyze_SST_abundance.py); sensibilitat exploratòria post-anàlisi: [sensitivity_SST_exclude_smallcohorts.py](code/sensitivity_SST_exclude_smallcohorts.py); gràfic: [make_SST_forest_plot.py](code/make_SST_forest_plot.py).
- Resultats: [resum JSON](results/SST_abundance_analysis_summary.json), [efectes per cohort snRNA-seq](results/SST_snRNA_cohort_effects.csv), [efectes Xenium](results/SST_Xenium_effects.csv), [recomptes per donant](results/SST_donor_level_counts.csv), [sensibilitat sense les dues cohorts més petites](results/SST_large_cohorts_sensitivity.json) i [gràfic forest plot](results/SST_relative_abundance_forest.png).
- Dependències executades: Python 3.12.3, pandas 2.3.3, pyarrow 22.0.0, statsmodels 0.15.0 i SciPy 1.18.1. La prova és només per a recerca/estudi, no un resultat mèdic o clínic.

**Nota d'abast temporal:** durant la comprovació exploratòria inicial, es van obrir dues pàgines d'articles anteriors a setembre de 2026. Els seus continguts no es van utilitzar en la hipòtesi, en l'anàlisi ni en la conclusió d'aquest informe. Les fonts bibliogràfiques substantives de sota són el pre-print de setembre de 2026 i el dipòsit de dades v2 alliberat aquell mes.

## Referències

[1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13622044/ "Endresz et al., Selective depletion of upper-layer somatostatin interneuron subtypes in schizophrenia, bioRxiv, 22 Sep 2026 (preprint)"
[2]: https://zenodo.org/records/22802546 "Endresz et al., cell-level annotations and differential expression data, Zenodo v2, 16 Sep 2026, CC BY 4.0"
[3]: https://github.com/stripathy/scz_celltype_paper "Repository for the September 2026 SST-subtype study and release notes on Zenodo versions"
