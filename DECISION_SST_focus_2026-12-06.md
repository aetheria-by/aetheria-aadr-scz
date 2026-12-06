# Decisão: prosseguir apenas com uma linha focal de subtipos SST

**Decisão de 6 de dezembro de 2026: prosseguir com uma etapa focal de validação de subtipos de interneurônios SST; manter encerrada a triagem ampla de expressão por gene em tecido bulk.** A nova linha é distinta: mede a proporção de tipos celulares identificados em dados de núcleo único, em vez de procurar genes diferencialmente expressos no tecido agregado. O sinal agregado justifica mais um teste focado, mas não confirma perda celular nem um achado clínico.

## O que a reanálise encontrou

Reanalisei metadados celulares públicos de sete coortes de snRNA-seq (469 doadores: 298 controles e 171 casos) e um conjunto Xenium separado (24 doadores: 12 por grupo). O teste primário pré-especificado foi a proporção do subtipo Sst_25 entre células neuronais aprovadas pelo controle de qualidade, com regressão por doador ajustada para idade e sexo e meta-análise por coorte. Os quatro subtipos SST destacados pela fonte (Sst_2, Sst_3, Sst_22 e Sst_25), somados em um desfecho secundário, tiveram menor abundância relativa em SCZ em todas as sete coortes: OR 0,76 (IC95% 0,63–0,92; p=0,013). Ao excluir as duas coortes menores, a direção persistiu nas cinco restantes: OR 0,77 (0,62–0,96; p=0,030). Esses efeitos referem-se à proporção de células capturadas, não a contagens histológicas.

O alvo primário, Sst_25 isolado, foi menos conclusivo na meta-análise snRNA-seq: OR 0,82 (0,61–1,09; p=0,143), com direção negativa em seis de sete coortes. Na sensibilidade sem as duas menores, o intervalo também incluiu ausência de diferença (OR 0,83; 0,59–1,16; p=0,198). Nos quatro testes individuais, Sst_2 e Sst_3 tiveram p nominais abaixo de 0,05, mas nenhum dos quatro passou BH-FDR de 5% nesta reanálise (q=0,062 para Sst_2/Sst_3; q=0,152 para Sst_22/Sst_25).

Na amostra Xenium analisada separadamente, Sst_25 apresentou menor proporção relativa em SCZ: OR 0,46 (IC95% 0,28–0,78; p=0,0057). É uma verificação de outra modalidade dentro do mesmo projeto de dados, não uma replicação externa independente da publicação de origem.

![Efeitos por coorte e meta-análises para Sst_25 e o agregado de quatro subtipos](results/SST_relative_abundance_forest.png)

## Por que a decisão é limitada

O resultado apoia continuar **somente** com a hipótese de composição celular em subtipos SST. O subtipo primário Sst_25 não atingiu significância na meta-análise snRNA-seq. Além disso, 63 de 469 doadores snRNA-seq (13,4%) não tiveram nenhuma célula Sst_25 capturada após o filtro de qualidade; isso torna a estimativa desse subtipo raro sensível à amostragem. A classificação de subtipos também é menos confiável para alguns tipos no painel Xenium: a fonte reporta F1 de 0,81 para Sst_25, mas 0,45 para Sst_22 e 0,44 para Sst_20 [1].

A tabela pública v2 não disponibiliza PMI, por isso a reanálise não o ajustou. Uma proporção menor em núcleos capturados pode refletir diferenças de captura, amostragem ou classificação e não demonstra, por si só, redução do número absoluto de neurônios. Os metadados liberados são dos mesmos conjuntos de doadores usados no pré-print; portanto, embora o cálculo por doador e o modelo sejam uma reanálise computacional nova, não constituem uma replicação independente. A fonte de 22 de setembro de 2026 é um pré-print ainda não revisado por pares [1].

O próximo critério de continuidade deve ser uma validação focal em doadores independentes, com identificação de subtipos SST, metadados de PMI e uma medida ortogonal de composição celular. Não recomendo reabrir a busca ampla por genes em bulk. A triagem anterior continua abortada, conforme o [relatório da triagem de expressão bulk](./NOTES_sources_and_results.md).

## Proveniência e arquivos

A análise usou `cell_metadata.parquet` v2 do Zenodo, liberado em 16/09/2026 sob CC BY 4.0 [2]. Escolhi v2 porque o repositório do projeto informa que a v1 tinha inconsistências de rótulo entre arquivos [3]. O arquivo recebido (53.610.605 bytes) teve MD5 `4e72994e55a2e28a1fe189e0652fa826`, idêntico ao checksum publicado. O protocolo foi congelado antes da análise; seu SHA-256 é `ad0fc7cabc56b18a8c74aec80a226dcd8fe8961244ebfeb03a1124d6c7721043`.

- Protocolo v1.0: [SCZ_SST_abundance_v1.0.md](protocols/SCZ_SST_abundance_v1.0.md).
- Código principal: [analyze_SST_abundance.py](code/analyze_SST_abundance.py); sensibilidade exploratória pós-análise: [sensitivity_SST_exclude_smallcohorts.py](code/sensitivity_SST_exclude_smallcohorts.py); gráfico: [make_SST_forest_plot.py](code/make_SST_forest_plot.py).
- Resultados: [resumo JSON](results/SST_abundance_analysis_summary.json), [efeitos por coorte snRNA-seq](results/SST_snRNA_cohort_effects.csv), [efeitos Xenium](results/SST_Xenium_effects.csv), [contagens por doador](results/SST_donor_level_counts.csv), [sensibilidade sem as duas menores coortes](results/SST_large_cohorts_sensitivity.json) e [gráfico forest plot](results/SST_relative_abundance_forest.png).
- Dependências executadas: Python 3.12.3, pandas 2.3.3, pyarrow 22.0.0, statsmodels 0.15.0 e SciPy 1.18.1. O teste é apenas para pesquisa/estudo, não um resultado médico ou clínico.

**Nota de escopo temporal:** durante a checagem exploratória inicial, foram abertas duas páginas de artigos anteriores a setembro de 2026. Seus conteúdos não foram usados na hipótese, na análise nem na conclusão deste relatório. As fontes bibliográficas substantivas abaixo são o pré-print de setembro de 2026 e o depósito de dados v2 liberado naquele mês.

## Referências

[1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13622044/ "Endresz et al., Selective depletion of upper-layer somatostatin interneuron subtypes in schizophrenia, bioRxiv, 22 Sep 2026 (preprint)"
[2]: https://zenodo.org/records/22802546 "Endresz et al., cell-level annotations and differential expression data, Zenodo v2, 16 Sep 2026, CC BY 4.0"
[3]: https://github.com/stripathy/scz_celltype_paper "Repository for the September 2026 SST-subtype study and release notes on Zenodo versions"
