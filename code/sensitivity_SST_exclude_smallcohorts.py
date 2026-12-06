#!/usr/bin/env python3
"""Post-hoc robustness check: re-meta-analyze after dropping the two smallest SN cohorts.

This sensitivity was run after the primary, frozen v1.0 analysis and is labeled
post-hoc. It is not a new hypothesis test or independent replication.
"""
import importlib.util
import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path('/workspace/aadr_scz_2026-12-06')
module_path = ROOT / 'code/analyze_SST_abundance.py'
spec = importlib.util.spec_from_file_location('sst_analysis', module_path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
effects = pd.read_csv(ROOT / 'results/SST_snRNA_cohort_effects.csv')
exclude = ['Batiuk', 'Multiome']
result = {'status': 'post-hoc sensitivity; excludes two smallest snRNA-seq cohorts',
          'excluded_cohorts': exclude, 'remaining_cohorts': sorted(set(effects.cohort) - set(exclude)),
          'endpoints': {}}
for endpoint in ['sst25', 'four']:
    x = effects[(effects.endpoint == endpoint) & effects.included & ~effects.cohort.isin(exclude)]
    result['endpoints'][endpoint] = module.reml_hksj(x)

xenium = pd.read_csv(ROOT / 'results/SST_Xenium_effects.csv')
row = xenium[(xenium.endpoint == 'sst25') & xenium.included].iloc[0]
result['xenium_sst25_OR_CI95'] = {
    'OR': float(row.OR_SCZ_vs_control),
    'CI95_low_OR': float(np.exp(row.CI95_low_logOR)),
    'CI95_high_OR': float(np.exp(row.CI95_high_logOR)),
    'p_two_sided': float(row.p_two_sided),
    'n_SCZ': int(row.n_SCZ), 'n_control': int(row.n_control),
}
out = ROOT / 'results/SST_large_cohorts_sensitivity.json'
out.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
