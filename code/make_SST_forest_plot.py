#!/usr/bin/env python3
"""Render a forest plot for the focused, donor-level SST abundance analysis."""
import importlib.util
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path('/workspace/aadr_scz_2026-12-06')
RES = ROOT / 'results'
coh = pd.read_csv(RES / 'SST_snRNA_cohort_effects.csv')
xen = pd.read_csv(RES / 'SST_Xenium_effects.csv')
summary = json.loads((RES / 'SST_abundance_analysis_summary.json').read_text())
sens = json.loads((RES / 'SST_large_cohorts_sensitivity.json').read_text())

spec = importlib.util.spec_from_file_location('sst_analysis', ROOT / 'code/analyze_SST_abundance.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

fig, axes = plt.subplots(1, 2, figsize=(12, 8.4), sharex=True)
subsets = [('sst25', 'Sst_25 (alvo primário)'), ('four', 'Agregado dos quatro subtipos SST')]
cohort_order = ['Batiuk', 'Frohlich', 'HBCC', 'MSSM1', 'MSSM2', 'McLean', 'Multiome']
for ax, (endpoint, title) in zip(axes, subsets):
    items = []
    c = coh[(coh.endpoint == endpoint) & coh.included].set_index('cohort')
    for name in cohort_order:
        row = c.loc[name]
        items.append((name, float(np.exp(row.logOR_SCZ_vs_control)),
                      float(np.exp(row.CI95_low_logOR)), float(np.exp(row.CI95_high_logOR)), 'cohort'))
    pooled = summary['meta_analysis'][endpoint]
    items.append(('SnRNA-seq: 7 coortes (REML-mKH)', pooled['OR_REML_mKH'],
                  pooled['CI95_low_OR'], pooled['CI95_high_OR'], 'pooled'))
    small = sens['endpoints'][endpoint]
    items.append(('Sensibilidade: sem 2 menores', small['OR_REML_mKH'],
                  small['CI95_low_OR'], small['CI95_high_OR'], 'sensitivity'))
    xr = xen[(xen.endpoint == endpoint) & xen.included].iloc[0]
    items.append(('Xenium (coorte separada)', float(np.exp(xr.logOR_SCZ_vs_control)),
                  float(np.exp(xr.CI95_low_logOR)), float(np.exp(xr.CI95_high_logOR)), 'xenium'))
    y = np.arange(len(items))[::-1]
    colors = {'cohort': '#3B6EA8', 'pooled': '#222222', 'sensitivity': '#D97706', 'xenium': '#20805D'}
    markers = {'cohort': 'o', 'pooled': 'D', 'sensitivity': 's', 'xenium': '^'}
    for yi, (label, est, low, high, kind) in zip(y, items):
        ax.errorbar(est, yi, xerr=[[est-low], [high-est]], fmt=markers[kind], color=colors[kind],
                    ecolor=colors[kind], elinewidth=1.3, capsize=3, markersize=6, zorder=3)
        ax.text(1.02, yi, label, transform=ax.get_yaxis_transform(), va='center', ha='left', fontsize=8.2)
    ax.axvline(1, color='#6b7280', linestyle='--', linewidth=1)
    ax.set_xscale('log')
    ax.set_xlim(0.045, 8.0)
    ax.set_ylim(-0.8, len(items)-0.2)
    ax.set_yticks([])
    ax.grid(axis='x', which='both', color='#e5e7eb', linewidth=0.8)
    ax.set_title(title, loc='left', fontsize=12, fontweight='bold', pad=12)
    ax.set_xlabel('OR de abundância relativa (SCZ / controle; escala log)', fontsize=9)
fig.suptitle('Subtipos SST: reanálise por doador de anotações celulares públicas',
             fontsize=14, fontweight='bold', y=0.99)
fig.text(0.5, 0.015,
         'Pontos e IC95%: modelos ajustados por idade e sexo; meta-análise REML com Hartung–Knapp modificado. '
         'Xenium é mantido separado. Reanálise dos mesmos conjuntos do pré-print, não replicação independente.',
         ha='center', va='bottom', fontsize=8, color='#4b5563', wrap=True)
fig.tight_layout(rect=[0.02, 0.055, 0.74, 0.96], w_pad=2.0)
out = RES / 'SST_relative_abundance_forest.png'
fig.savefig(out, dpi=220, bbox_inches='tight', facecolor='white')
print(out)
