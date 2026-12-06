# Leave-one-cohort-out sensitivity — SST aggregate outcome

**Status:** exploratory post-analysis check; not pre-specified and not independent replication.

## Main result

For the aggregate outcome `four` — the sum of Sst_2, Sst_3, Sst_22 and Sst_25 — the estimate remained in the negative direction in all seven analyses, each removing one cohort. The ORs ranged from **0.724 to 0.799**. In six of the seven exclusions, the 95% CI remained below 1; on excluding Frohlich, the CI narrowly crossed the null (**OR 0.799; 95% CI 0.635–1.005; p=0.0536**).

| Cohort excluded | REML-mKH OR | 95% CI of OR | Two-sided p | REML τ² |
|---|---:|---:|---:|---:|
| Batiuk | 0.766 | 0.626–0.937 | 0.0192 | 0.000000 |
| Frohlich | 0.799 | 0.635–1.005 | 0.0536 | 0.000000 |
| HBCC | 0.730 | 0.567–0.942 | 0.0246 | 0.003232 |
| MSSM1 | 0.777 | 0.634–0.954 | 0.0248 | 0.000000 |
| MSSM2 | 0.724 | 0.575–0.913 | 0.0157 | 0.000000 |
| McLean | 0.763 | 0.612–0.950 | 0.0250 | 0.000875 |
| Multiome | 0.765 | 0.625–0.938 | 0.0196 | 0.000000 |

As a check, the run with all seven cohorts reproduced the original meta-analysis of the same outcome: **OR=0.7623; 95% CI 0.6298–0.9227; p=0.01317**.

## Interpretation and limitations

The direction of the signal is stable to the individual removal of cohorts, with no reversals. Significance at the conventional 0.05 threshold is not fully stable: on removing Frohlich, p rises to 0.0536 and the CI includes 1. This indicates moderate sensitivity of the dichotomous inference, not a reversal of the effect. The analysis continues to be based on the same seven cohorts and the same donors as the source dataset; it does not constitute independent validation.

The per-cohort estimates already calculated at donor level were reused, with the same original model adjusted for diagnosis, standardised age and sex, HC3 standard errors, REML and modified Hartung–Knapp. PMI was not available in the v2 metadata and was not adjusted for. The result describes **relative abundance captured in the dataset**, not histological cell count in vivo. With only seven cohorts, the meta-analysis and the exclusions remain imprecise and inherit design, measurement and annotation limitations from the dataset.

The check used only the aggregate file of per-cohort effects, without reopening or altering the public dataset, and exposes no identifiers or individual values. The dataset provenance recorded in the original analysis is Zenodo v2, DOI [10.5281/zenodo.22802546](https://doi.org/10.5281/zenodo.22802546), CC BY 4.0 licence. For research/study use; not medical results.

## Reproducible files

- Code: `code/sensitivity_SST_leave_one_cohort_out.py`
- Complete numerical table: `results/SST_leave_one_cohort_out.csv`
- JSON summary, with hashes and metadata: `results/SST_leave_one_cohort_out_summary.json`
