# Protocolo pré-especificado — abundância de Sst_25 em esquizofrenia

**Identificador:** AADR-SCZ-SST-2026-12-06 v1.0  
**Status:** congelado antes da análise computacional; versão e hash serão registrados no resultado.  
**Objetivo:** testar uma hipótese focal de composição celular, distinta da triagem anterior de expressão diferencial por gene em tecido bulk.

## Hipótese e desfecho

Hipótese primária: a proporção de células do subtipo neuronal Sst_25 entre todas as células neuronais avaliadas é menor em casos SCZ do que em controles. A hipótese foi escolhida a partir do pré-print de 22/09/2026, que reporta alterações de abundância em subtipos SST de camadas superiores e validação espacial para alguns deles; o pré-print não é tratado como evidência clínica nem como publicação revisada por pares.

Unidade de análise: doador, não célula. Desfecho por doador: log-odds empírica de Sst_25 versus outras células neuronais, `log((n_Sst25 + 0,5)/(n_neurônios - n_Sst25 + 0,5))`, usando somente células aprovadas pelo controle de qualidade (`qc_pass`) e rótulos celulares harmonizados da versão v2 do depósito. Coorte Xenium espacial será analisada separadamente como checagem de modalidade, não combinada com snRNA-seq.

## Modelo

Em cada uma das sete coortes snRNA-seq, ajustar regressão linear do log-odds por diagnóstico (SCZ versus controle), idade padronizada e sexo. A idade/sexo serão incluídos quando observados; a tabela pública não inclui PMI, portanto este reprocessamento não poderá ajustar PMI. Excluir de uma regressão ajustada doadores sem diagnóstico ou covariáveis requeridas e registrar os números por coorte. Excluir uma coorte da meta-análise se faltar um dos grupos ou se houver menos de 5 doadores em qualquer grupo após os filtros.

Combinar estimativas por coorte em meta-análise de efeitos aleatórios REML com teste Hartung–Knapp; mostrar também cada efeito individual, intervalo de 95%, heterogeneidade e proporção de sinais negativos. Teste primário bicaudal, α=0,05. Medidas secundárias pré-especificadas: (i) log-odds para soma dos quatro subtipos que o pré-print reporta com FDR<0,05 (Sst_2, Sst_3, Sst_22, Sst_25), meta-analisada do mesmo modo; (ii) estimativas para cada um dos quatro subtipos, com BH dentro dessa família de quatro. A checagem Xenium de Sst_25 é descritiva/estimativa separada.

## Proveniência e limites

Fonte primária: `cell_metadata.parquet`, versão v2, DOI 10.5281/zenodo.22802546, depósito aberto sob CC BY 4.0. O artigo/preprint de origem reúne sete conjuntos snRNA-seq e um Xenium; a reanálise usa as anotações e amostras publicadas por esse grupo. Portanto, o cálculo é uma reanálise auditável dos mesmos doadores/datasets, não replicação independente. Não há contagens gênicas brutas no arquivo de metadados, e proporção de núcleos capturados não equivale diretamente a contagem histológica de células in vivo. Os resultados são apenas para pesquisa/estudo, não médicos ou clínicos.

Fontes registradas em 06/12/2026:
- Pré-print: https://www.biorxiv.org/content/10.64898/2026.09.18.752621v1.full.pdf
- Dados v2 (CC BY 4.0): https://zenodo.org/records/22802546
- Código da análise publicada: https://github.com/stripathy/scz_celltype_paper
