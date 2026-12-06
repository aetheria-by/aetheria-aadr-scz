#!/usr/bin/env python3
"""Focused reanalysis of public cell-type annotations for AADR schizophrenia.

Protocol: protocols/SCZ_SST_abundance_v1.0.md (SHA-256 recorded in output).
Input: Zenodo record 10.5281/zenodo.22802546, CC BY 4.0.
This is a donor-level cell-composition reanalysis, not gene-level DE and not
an independent replication of the source preprint's samples.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow
import scipy
from scipy.optimize import minimize_scalar
from scipy.stats import t as tdist
import statsmodels
import statsmodels.formula.api as smf

ROOT = Path('/workspace/aadr_scz_2026-12-06')
INPUT = ROOT / 'data/cell_metadata_zenodo_22802546.parquet'
PROTOCOL = ROOT / 'protocols/SCZ_SST_abundance_v1.0.md'
OUT = ROOT / 'results'
OUT.mkdir(parents=True, exist_ok=True)
PRIMARY = ['Sst_25']
FOUR_REPORTED = ['Sst_2', 'Sst_3', 'Sst_22', 'Sst_25']
MIN_GROUP_N = 5
NEURON_CLASSES = {'GABAergic', 'Glutamatergic'}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def donor_table(df: pd.DataFrame, spatial: bool = False) -> pd.DataFrame:
    d = df.copy()
    qc = d['qc_pass'].astype(str).str.lower().eq('true')
    d = d.loc[qc].copy()
    if spatial:
        d = d.loc[(d['modality'] == 'Xenium') & (d['spatial_domain'] == 'Cortical')].copy()
    else:
        d = d.loc[d['modality'].eq('snRNA-seq')].copy()
    d = d.loc[d['class'].isin(NEURON_CLASSES)].copy()
    if d.empty:
        return pd.DataFrame()

    # A donor must have consistent covariates and diagnosis within each cohort.
    for col in ['diagnosis', 'sex', 'age']:
        inconsistent = d.groupby(['cohort', 'donor'])[col].nunique(dropna=False)
        if (inconsistent > 1).any():
            raise ValueError(f'Inconsistent {col} within cohort/donor.')

    d['is_scz'] = d['diagnosis'].eq('SCZ').astype(int)
    d['is_sst25'] = d['supertype'].eq('Sst_25').astype(int)
    d['is_four'] = d['supertype'].isin(FOUR_REPORTED).astype(int)
    for typ in FOUR_REPORTED:
        d[f'is_{typ}'] = d['supertype'].eq(typ).astype(int)

    agg = d.groupby(['cohort', 'donor'], observed=True).agg(
        diagnosis=('diagnosis', 'first'),
        sex=('sex', 'first'),
        age=('age', 'first'),
        n_neurons=('cell_id', 'size'),
        n_sst25=('is_sst25', 'sum'),
        n_four=('is_four', 'sum'),
        **{f'n_{typ}': (f'is_{typ}', 'sum') for typ in FOUR_REPORTED},
    ).reset_index()
    agg['case'] = agg['diagnosis'].eq('SCZ').astype(int)
    for col, count in [('sst25', 'n_sst25'), ('four', 'n_four')] + [(typ, f'n_{typ}') for typ in FOUR_REPORTED]:
        agg[f'p_{col}'] = agg[count] / agg['n_neurons']
        agg[f'logit_{col}'] = np.log((agg[count] + 0.5) / (agg['n_neurons'] - agg[count] + 0.5))
    return agg


def fit_cohort_effects(donors: pd.DataFrame, modality: str) -> pd.DataFrame:
    endpoints = ['sst25', 'four'] + FOUR_REPORTED
    rows = []
    for cohort, g0 in donors.groupby('cohort', sort=True):
        g = g0.dropna(subset=['diagnosis', 'sex', 'age']).copy()
        g['age_z'] = (g['age'] - g['age'].mean()) / g['age'].std(ddof=0)
        n_scz = int((g['case'] == 1).sum())
        n_ctl = int((g['case'] == 0).sum())
        if min(n_scz, n_ctl) < MIN_GROUP_N:
            for ep in endpoints:
                rows.append({'modality': modality, 'cohort': cohort, 'endpoint': ep,
                             'n_donors': len(g), 'n_SCZ': n_scz, 'n_control': n_ctl,
                             'included': False, 'reason': 'fewer than 5 donors in one group'})
            continue
        for ep in endpoints:
            model = smf.ols(f'logit_{ep} ~ case + age_z + C(sex)', data=g).fit(cov_type='HC3', use_t=True)
            ci = model.conf_int().loc['case']
            rows.append({
                'modality': modality, 'cohort': cohort, 'endpoint': ep,
                'n_donors': int(model.nobs), 'n_SCZ': n_scz, 'n_control': n_ctl,
                'included': True, 'reason': '',
                'logOR_SCZ_vs_control': float(model.params['case']),
                'SE_HC3': float(model.bse['case']),
                'OR_SCZ_vs_control': float(np.exp(model.params['case'])),
                'CI95_low_logOR': float(ci.iloc[0]), 'CI95_high_logOR': float(ci.iloc[1]),
                'p_two_sided': float(model.pvalues['case']),
                'negative_direction': bool(model.params['case'] < 0),
            })
    return pd.DataFrame(rows)


def reml_hksj(effects: pd.DataFrame) -> dict:
    x = effects.dropna(subset=['logOR_SCZ_vs_control', 'SE_HC3']).copy()
    y = x['logOR_SCZ_vs_control'].to_numpy(float)
    v = np.square(x['SE_HC3'].to_numpy(float))
    k = len(y)
    if k < 2:
        return {'k': k, 'status': 'insufficient cohorts'}

    def profile_neg_reml(tau2: float) -> float:
        w = 1.0 / (v + tau2)
        mu = np.sum(w * y) / np.sum(w)
        # Restricted log-likelihood up to additive constants.
        return 0.5 * (np.sum(np.log(v + tau2)) + np.log(np.sum(w)) + np.sum(w * np.square(y - mu)))

    upper = max(1.0, 1000.0 * float(np.max(v)), 1000.0 * float(np.var(y, ddof=1)))
    opt = minimize_scalar(profile_neg_reml, bounds=(0.0, upper), method='bounded', options={'xatol': 1e-12})
    tau2 = float(opt.x) if opt.success and profile_neg_reml(float(opt.x)) < profile_neg_reml(0.0) else 0.0
    w = 1.0 / (v + tau2)
    mu = float(np.sum(w * y) / np.sum(w))
    q_re = float(np.sum(w * np.square(y - mu)) / (k - 1))
    # Modified Hartung-Knapp: do not shrink the model-based variance below 1/sum(w).
    se_hk = float(math.sqrt(max(q_re, 1.0) / np.sum(w)))
    tstat = mu / se_hk
    p_hk = float(2 * tdist.sf(abs(tstat), df=k - 1))
    crit = float(tdist.ppf(0.975, df=k - 1))
    ci_low, ci_high = mu - crit * se_hk, mu + crit * se_hk

    wf = 1.0 / v
    mu_fixed = float(np.sum(wf * y) / np.sum(wf))
    q_fixed = float(np.sum(wf * np.square(y - mu_fixed)))
    df_q = k - 1
    i2 = max(0.0, (q_fixed - df_q) / q_fixed) if q_fixed > 0 else 0.0
    return {
        'k': k, 'tau2_REML': tau2,
        'logOR_REML_mKH': mu, 'SE_mKH': se_hk,
        'OR_REML_mKH': float(np.exp(mu)),
        'CI95_low_logOR': float(ci_low), 'CI95_high_logOR': float(ci_high),
        'CI95_low_OR': float(np.exp(ci_low)), 'CI95_high_OR': float(np.exp(ci_high)),
        't_mKH': float(tstat), 'df': k - 1, 'p_two_sided_mKH': p_hk,
        'n_negative_cohorts': int(np.sum(y < 0)), 'n_positive_cohorts': int(np.sum(y > 0)),
        'fixed_effect_logOR_sensitivity': mu_fixed,
        'fixed_effect_OR_sensitivity': float(np.exp(mu_fixed)),
        'Cochran_Q_fixed': q_fixed, 'I2_fixed': float(i2),
    }


def main() -> None:
    raw = pd.read_parquet(INPUT)
    required = {'cell_id', 'donor', 'cohort', 'modality', 'class', 'supertype', 'diagnosis', 'sex', 'age', 'qc_pass', 'spatial_domain'}
    missing = required.difference(raw.columns)
    if missing:
        raise ValueError(f'Missing required columns: {sorted(missing)}')
    if raw['cell_id'].duplicated().any():
        raise ValueError('Duplicate cell_id values found.')

    sn = donor_table(raw, spatial=False)
    xen = donor_table(raw, spatial=True)
    if sn.empty or xen.empty:
        raise ValueError('One modality produced no eligible neuronal donors.')
    counts = pd.concat([sn.assign(modality='snRNA-seq'), xen.assign(modality='Xenium')], ignore_index=True)
    counts.to_csv(OUT / 'SST_donor_level_counts.csv', index=False)

    cohort_effects = fit_cohort_effects(sn, 'snRNA-seq')
    xen_effects = fit_cohort_effects(xen, 'Xenium')
    cohort_effects.to_csv(OUT / 'SST_snRNA_cohort_effects.csv', index=False)
    xen_effects.to_csv(OUT / 'SST_Xenium_effects.csv', index=False)

    summaries = {}
    meta_p = {}
    for ep in ['sst25', 'four'] + FOUR_REPORTED:
        included = cohort_effects.loc[(cohort_effects['endpoint'] == ep) & cohort_effects['included']]
        summaries[ep] = reml_hksj(included)
        meta_p[ep] = summaries[ep].get('p_two_sided_mKH', np.nan)
    # BH family adjustment across the four individually reported supertypes.
    pvals = np.array([meta_p[x] for x in FOUR_REPORTED], dtype=float)
    order = np.argsort(pvals)
    q = np.empty_like(pvals)
    q[order] = np.minimum.accumulate((pvals[order] * len(pvals) / np.arange(1, len(pvals) + 1))[::-1])[::-1]
    q = np.clip(q, 0, 1)
    summaries['individual_subtype_BH_q'] = {typ: float(q[i]) for i, typ in enumerate(FOUR_REPORTED)}
    # Xenium is one modality cohort: report Sst_25 only as a separate case-control estimate.
    xe = xen_effects.loc[(xen_effects['endpoint'] == 'sst25') & xen_effects['included']]
    summaries['Xenium_sst25'] = xe.iloc[0].to_dict() if len(xe) else {'status': 'not estimable'}

    cohort_table = []
    for cohort, g in sn.groupby('cohort'):
        cohort_table.append({
            'cohort': cohort,
            'n_donors': int(len(g)),
            'n_SCZ': int((g['case'] == 1).sum()),
            'n_control': int((g['case'] == 0).sum()),
            'age_min': float(g['age'].min()), 'age_max': float(g['age'].max()),
            'n_donors_zero_Sst25': int((g['n_sst25'] == 0).sum()),
        })

    summary = {
        'analysis_id': 'AADR-SCZ-SST-2026-12-06-v1.0',
        'script_version': '0.1.0',
        'input_file': str(INPUT),
        'input_md5': hashlib.md5(INPUT.read_bytes()).hexdigest(),
        'protocol_file': str(PROTOCOL),
        'protocol_sha256': sha256(PROTOCOL),
        'source_record': 'Zenodo v2, DOI 10.5281/zenodo.22802546, CC BY 4.0',
        'input_n_cells': int(len(raw)),
        'input_n_donors_all': int(raw[['cohort', 'donor']].drop_duplicates().shape[0]),
        'input_n_donors_snRNA': int(sn[['cohort', 'donor']].drop_duplicates().shape[0]),
        'input_n_donors_Xenium': int(xen[['cohort', 'donor']].drop_duplicates().shape[0]),
        'n_qc_pass_cells': int(raw['qc_pass'].astype(str).str.lower().eq('true').sum()),
        'primary_endpoint': 'Sst_25 among QC-passed GABAergic + Glutamatergic cells, donor-level log-odds',
        'secondary_composite': FOUR_REPORTED,
        'model': 'per-cohort OLS on donor log-odds ~ SCZ + z(age) + sex; HC3 robust SE; REML random-effects, modified Hartung-Knapp meta-analysis',
        'pmi_adjusted': False,
        'pmi_limitation': 'PMI is not provided in the v2 cell_metadata.parquet.',
        'minimum_group_size': MIN_GROUP_N,
        'cohort_sizes_after_QC': cohort_table,
        'meta_analysis': summaries,
        'package_versions': {
            'python': __import__('sys').version,
            'pandas': pd.__version__, 'pyarrow': pyarrow.__version__,
            'statsmodels': statsmodels.__version__, 'scipy': scipy.__version__,
        },
        'interpretation': 'Research/study only; cell capture proportions are not direct histological cell counts. Same cohorts as the source preprint; this is not independent donor replication.',
    }
    out = OUT / 'SST_abundance_analysis_summary.json'
    out.write_text(json.dumps(summary, indent=2, default=str) + '\n')
    print(json.dumps(summary, indent=2, default=str))
    print('\nCohort effects:')
    print(cohort_effects.loc[cohort_effects['endpoint'].isin(['sst25', 'four']),
                             ['cohort','endpoint','n_donors','n_SCZ','n_control','logOR_SCZ_vs_control','OR_SCZ_vs_control','CI95_low_logOR','CI95_high_logOR','p_two_sided','included']].to_string(index=False))
    print('\nXenium Sst_25:')
    print(xen_effects.loc[xen_effects['endpoint'].eq('sst25')].to_string(index=False))


if __name__ == '__main__':
    main()
