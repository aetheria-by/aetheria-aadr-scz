# Sensibilidade leave-one-cohort-out — desfecho agregado SST

**Status:** checagem exploratória pós-análise; não pré-especificada e não é replicação independente.

## Resultado principal

Para o desfecho agregado `four` — soma de Sst_2, Sst_3, Sst_22 e Sst_25 — a estimativa permaneceu na direção negativa em todas as sete análises, cada uma removendo uma coorte. As ORs variaram de **0,724 a 0,799**. Em seis das sete exclusões, o IC95% permaneceu abaixo de 1; ao excluir Frohlich, o IC cruzou por pouco o nulo (**OR 0,799; IC95% 0,635–1,005; p=0,0536**).

| Coorte excluída | OR REML-mKH | IC95% da OR | p bilateral | τ² REML |
|---|---:|---:|---:|---:|
| Batiuk | 0,766 | 0,626–0,937 | 0,0192 | 0,000000 |
| Frohlich | 0,799 | 0,635–1,005 | 0,0536 | 0,000000 |
| HBCC | 0,730 | 0,567–0,942 | 0,0246 | 0,003232 |
| MSSM1 | 0,777 | 0,634–0,954 | 0,0248 | 0,000000 |
| MSSM2 | 0,724 | 0,575–0,913 | 0,0157 | 0,000000 |
| McLean | 0,763 | 0,612–0,950 | 0,0250 | 0,000875 |
| Multiome | 0,765 | 0,625–0,938 | 0,0196 | 0,000000 |

Como verificação, a execução com as sete coortes reproduziu a meta-análise original do mesmo desfecho: **OR=0,7623; IC95% 0,6298–0,9227; p=0,01317**.

## Interpretação e limites

A direção do sinal é estável à remoção individual de coortes, sem inversões. A significância pelo limiar convencional de 0,05 não é totalmente estável: ao retirar Frohlich, o p passa a 0,0536 e o IC inclui 1. Isso indica sensibilidade moderada da inferência dicotômica, não inversão do efeito. A análise continua baseada nas mesmas sete coortes e nos mesmos doadores do conjunto de origem; não constitui validação independente.

Foram reutilizadas as estimativas por coorte já calculadas no nível do doador, com o mesmo modelo original ajustado por diagnóstico, idade padronizada e sexo, erros-padrão HC3, REML e Hartung–Knapp modificado. PMI não estava disponível nos metadados v2 e não foi ajustado. O resultado descreve **abundância relativa capturada no dataset**, não contagem histológica de células in vivo. Com apenas sete coortes, a meta-análise e as exclusões seguem imprecisas e herdam limitações de desenho, medição e anotação do conjunto de dados.

A checagem usou somente o arquivo agregado de efeitos por coorte, sem reabrir ou alterar o dataset público, e não expõe identificadores nem valores individuais. A proveniência do dataset registrada na análise original é Zenodo v2, DOI [10.5281/zenodo.22802546](https://doi.org/10.5281/zenodo.22802546), licença CC BY 4.0. Uso para pesquisa/estudo; não são resultados médicos.

## Arquivos reprodutíveis

- Código: `code/sensitivity_SST_leave_one_cohort_out.py`
- Tabela numérica completa: `results/SST_leave_one_cohort_out.csv`
- Sumário em JSON, com hashes e metadados: `results/SST_leave_one_cohort_out_summary.json`
