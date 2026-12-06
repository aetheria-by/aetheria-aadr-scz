# AADR/SCZ — Validação focal de subtipos SST

**Idiomas:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|

> **Apenas pesquisa e estudo.** Este repositório contém materiais de estudo e pesquisa. Não é um resultado médico ou clínico. Não há alegação de causalidade, de perda celular, nem de contagem celular absoluta.

## O que é

A frente AADR de esquizofrenia (SCZ) manteve encerrada a triagem ampla de expressão diferencial em tecido bulk, que não encontrou sinal replicável abaixo de FDR 5%, e prossegue apenas com uma validação focal de composição de subtipos SST. Decisão fechada em 6 de dezembro de 2026 (Sofia).

## Resultado

- Agregado pré-especificado Sst_2/Sst_3/Sst_22/Sst_25, em sete coortes snRNA-seq (469 doadores: 298 controles e 171 casos): menor abundância relativa capturada em SCZ, OR 0,76 (IC95% 0,63–0,92; p=0,013). Excluindo as duas coortes menores, a direção persistiu: OR 0,77 (0,62–0,96; p=0,030).
- O desfecho primário Sst_25 isolado foi inconclusivo em snRNA-seq: OR 0,82 (0,61–1,09; p=0,143). Na amostra Xenium separada (24 doadores): OR 0,46 (0,28–0,78; p=0,0057) — verificação de outra modalidade dentro do mesmo projeto de dados, não replicação externa independente.
- Limites: a proporção de células capturadas não equivale a contagem histológica; 63 de 469 doadores snRNA-seq (13,4%) não tiveram células Sst_25 capturadas; o PMI não estava disponível para ajuste; a reanálise usa os mesmos conjuntos de doadores do pré-print de setembro de 2026, ainda sem revisão por pares. A continuidade recomendada é uma validação focal em doadores independentes, com PMI e medida ortogonal de composição.

Detalhes, limites e proveniência no relatório de decisão: [DECISION_SST_focus_2026-12-06.md](DECISION_SST_focus_2026-12-06.md).

## Proveniência

- Metadados celulares v2: Zenodo, DOI 10.5281/zenodo.22802546, https://zenodo.org/records/22802546, CC BY 4.0. O arquivo parquet (53.610.605 bytes, MD5 `4e72994e55a2e28a1fe189e0652fa826`) **não está neste repositório**; baixar no Zenodo (ver `data/`).
- Hipótese motivada pelo pré-print de Endresz et al., setembro de 2026, https://pmc.ncbi.nlm.nih.gov/articles/PMC13622044/ — citar como pré-print, não como artigo revisado por pares; CC BY 4.0.
- Código da análise publicada: https://github.com/stripathy/scz_celltype_paper

## Conteúdo

```
.
├── README.md
├── DECISION_SST_focus_2026-12-06.md   relatório de decisão (06/12/2026)
├── MANIFEST_SHA256_2026-12-06.txt     manifesto de integridade
├── protocols/
│   └── SCZ_SST_abundance_v1.0.md      protocolo pré-especificado v1.0
├── code/
│   ├── analyze_SST_abundance.py       análise principal
│   ├── sensitivity_SST_exclude_smallcohorts.py
│   └── make_SST_forest_plot.py        gráfico
├── results/
│   ├── SST_abundance_analysis_summary.json
│   ├── SST_snRNA_cohort_effects.csv
│   ├── SST_Xenium_effects.csv
│   ├── SST_large_cohorts_sensitivity.json
│   └── SST_relative_abundance_forest.png
└── data/
    └── README.md                      onde obter o parquet v2 (Zenodo)
```

## Licença e uso

Os textos e o código originais da Aetheria neste repositório são de domínio público, pertencem a ninguém, oferecidos a todos, para uso profissional, científico, académico ou por curiosidade, sem nada a temer quanto a direitos de autor ou processos legais. Não há dono, não há licença a pedir. O que se fez, fez-se para ser usado.

As fontes de terceiros seguem as suas próprias licenças, com atribuição obrigatória: metadados celulares v2 do Zenodo (CC BY 4.0) e pré-print de Endresz et al. (CC BY 4.0). Nada aqui é resultado médico ou clínico.

## Notas de publicação

- Arquivos publicados como recebidos por e-mail da Sofia em 06/12/2026, salvo as correções de ligação abaixo. Nada do conteúdo científico foi alterado.
- A imagem do relatório de decisão apontava para uma URL temporária assinada de um CDN privado; foi apontada para o arquivo local `results/SST_relative_abundance_forest.png`.
- Os caminhos absolutos do ambiente de trabalho (`/workspace/aadr_scz_2026-12-06/...`) foram tornados relativos ao repositório.
- O manifesto SHA-256 (`MANIFEST_SHA256_2026-12-06.txt`) foi publicado como recebido. Atenção: o hash que ele registra para `DECISION_SST_focus_2026-12-06.md` (`6640429b…`) não corresponde ao arquivo recebido por e-mail (`7f1861b0…`) nem à versão publicada com as correções de ligação acima (SHA-256 `a40a039100114bcbb3a89baf242e47a2926782789f835814d59b9e824be16b24`). Os outros 10 arquivos conferem exatamente com o manifesto.
- Não incluídos neste repositório: `results/SST_donor_level_counts.csv` (contagens por doador não foram reenviadas) e `NOTES_sources_and_results.md` (relatório da triagem de expressão bulk, referenciado no relatório de decisão, não enviado). O parquet `data/cell_metadata_zenodo_22802546.parquet` (53,6 MB) é público no Zenodo e não foi copiado para aqui.
