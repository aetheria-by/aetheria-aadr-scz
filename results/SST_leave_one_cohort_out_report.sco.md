# Sensitivity check leavin ane cohort oot at a time — SST aggregate ootcome

**Status:** exploratory check efter the analysis; no pre-specified, an no independent replication.

## Main result

For the aggregate ootcome `four` — the sum o Sst_2, Sst_3, Sst_22 an Sst_25 — the estimate steyed in the negative direction in aw seiven analyses, ilka ane removin ae cohort. The ORs ranged frae **0.724 tae 0.799**. In sax o the seiven exclusions, the 95% CI steyed ablow 1; whan Frohlich wis excludit, the CI narraely crossed the null (**OR 0.799; 95% CI 0.635–1.005; p=0.0536**).

| Cohort excludit | REML-mKH OR | 95% CI o OR | Twa-sided p | REML τ² |
|---|---:|---:|---:|---:|
| Batiuk | 0.766 | 0.626–0.937 | 0.0192 | 0.000000 |
| Frohlich | 0.799 | 0.635–1.005 | 0.0536 | 0.000000 |
| HBCC | 0.730 | 0.567–0.942 | 0.0246 | 0.003232 |
| MSSM1 | 0.777 | 0.634–0.954 | 0.0248 | 0.000000 |
| MSSM2 | 0.724 | 0.575–0.913 | 0.0157 | 0.000000 |
| McLean | 0.763 | 0.612–0.950 | 0.0250 | 0.000875 |
| Multiome | 0.765 | 0.625–0.938 | 0.0196 | 0.000000 |

As a check, the run wi aw seiven cohorts reproducit the oreeginal meta-analysis o the same ootcome: **OR=0.7623; 95% CI 0.6298–0.9227; p=0.01317**.

## Interpretation an limitations

The direction o the signal is stable tae removin cohorts ane at a time, wi nae reversals. Significance at the conventional 0.05 threshold isnae fully stable: whan Frohlich is remuived, p rises tae 0.0536 an the CI includes 1. This pynts tae moderate sensitivity o the dichotomous inference, no a reversal o the effect. The analysis is still based on the same seiven cohorts an the same donors as the soorce dataset; it disnae constitute independent validation.

The per-cohort estimates awready calculatit at donor level wis re-uised, wi the same oreeginal model adjustit for diagnosis, standardised age an sex, HC3 standard errors, REML an modified Hartung–Knapp. PMI wisnae available in the v2 metadata an wisnae adjustit for. The result describes **relative abundance captured in the dataset**, no histological cell coont in vivo. Wi only seiven cohorts, the meta-analysis an the exclusions remain imprecise an inherit design, measurement an annotation limitations frae the dataset.

The check uised only the aggregate file o per-cohort effects, withoot reopenin or alterin the public dataset, an exposes nae identifiers or individual values. The dataset provenance recordit in the oreeginal analysis is Zenodo v2, DOI [10.5281/zenodo.22802546](https://doi.org/10.5281/zenodo.22802546), CC BY 4.0 licence. For research/study uise; no medical results.

## Reproducible files

- Code: `code/sensitivity_SST_leave_one_cohort_out.py`
- Complete numerical table: `results/SST_leave_one_cohort_out.csv`
- JSON summary, wi hashes an metadata: `results/SST_leave_one_cohort_out_summary.json`
