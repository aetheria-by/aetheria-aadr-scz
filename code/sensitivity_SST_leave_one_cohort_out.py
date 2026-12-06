#!/usr/bin/env python3
"""Exploratory leave-one-cohort-out sensitivity for the pre-specified `four` endpoint.

Uses only donor-level *cohort effect estimates* already written by the primary
analysis. It does not reopen or alter the public dataset, and it never reads or
exports individual donor observations. The REML/modified Hartung-Knapp function
is imported unchanged from analyze_SST_abundance.py.
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
INPUT_EFFECTS = RESULTS / "SST_snRNA_cohort_effects.csv"
INPUT_SUMMARY = RESULTS / "SST_abundance_analysis_summary.json"
OUTPUT_CSV = RESULTS / "SST_leave_one_cohort_out.csv"
OUTPUT_JSON = RESULTS / "SST_leave_one_cohort_out_summary.json"

# Reuse the exact REML/modified Hartung-Knapp implementation from the original
# analysis rather than maintaining a second estimator implementation.
sys.path.insert(0, str(ROOT / "code"))
from analyze_SST_abundance import reml_hksj  # noqa: E402


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def close_enough(actual: float, expected: float, *, tol: float = 1e-10) -> bool:
    return math.isclose(float(actual), float(expected), rel_tol=tol, abs_tol=tol)


def main() -> None:
    effects = pd.read_csv(INPUT_EFFECTS)
    required = {
        "modality", "cohort", "endpoint", "included",
        "logOR_SCZ_vs_control", "SE_HC3",
    }
    missing = required.difference(effects.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    # The secondary aggregate is the existing `four` endpoint (Sst_2 + Sst_3 +
    # Sst_22 + Sst_25). No endpoint is constructed or tested here.
    selected = effects.loc[
        (effects["modality"] == "snRNA-seq")
        & (effects["endpoint"] == "four")
        & (effects["included"].astype(str).str.lower().isin(["true", "1"]))
    ].copy()
    if selected["cohort"].duplicated().any():
        raise ValueError("Expected one included `four` estimate per cohort.")
    if len(selected) != 7:
        raise ValueError(f"Expected exactly seven included cohorts; found {len(selected)}.")
    if selected[["logOR_SCZ_vs_control", "SE_HC3"]].isna().any().any():
        raise ValueError("Missing effect or standard error in included cohorts.")
    if (selected["SE_HC3"] <= 0).any():
        raise ValueError("Standard errors must be positive.")

    full = reml_hksj(selected)
    primary_summary = json.loads(INPUT_SUMMARY.read_text(encoding="utf-8"))
    expected = primary_summary["meta_analysis"]["four"]
    for key in ("tau2_REML", "logOR_REML_mKH", "SE_mKH", "OR_REML_mKH",
                "CI95_low_OR", "CI95_high_OR", "p_two_sided_mKH"):
        if not close_enough(full[key], expected[key]):
            raise AssertionError(
                f"Full-data check failed for {key}: {full[key]} != {expected[key]}"
            )

    records: list[dict] = []
    for excluded in selected["cohort"].astype(str).tolist():
        fit = reml_hksj(selected.loc[selected["cohort"].astype(str) != excluded])
        records.append({
            "excluded_cohort": excluded,
            "k": int(fit["k"]),
            "tau2_REML": fit["tau2_REML"],
            "logOR_REML_mKH": fit["logOR_REML_mKH"],
            "SE_mKH": fit["SE_mKH"],
            "OR_REML_mKH": fit["OR_REML_mKH"],
            "CI95_low_OR": fit["CI95_low_OR"],
            "CI95_high_OR": fit["CI95_high_OR"],
            "t_mKH": fit["t_mKH"],
            "df": int(fit["df"]),
            "p_two_sided_mKH": fit["p_two_sided_mKH"],
            "n_negative_cohorts": int(fit["n_negative_cohorts"]),
            "n_positive_cohorts": int(fit["n_positive_cohorts"]),
        })

    out = pd.DataFrame.from_records(records)
    out.to_csv(OUTPUT_CSV, index=False, float_format="%.12g")
    effect_range = [float(out["OR_REML_mKH"].min()), float(out["OR_REML_mKH"].max())]
    all_below_null = bool((out["CI95_high_OR"] < 1.0).all())
    all_negative = bool((out["logOR_REML_mKH"] < 0.0).all())
    p_min, p_max = float(out["p_two_sided_mKH"].min()), float(out["p_two_sided_mKH"].max())

    summary = {
        "analysis_id": "AADR-SCZ-SST-2026-12-06-v1.0-LOO",
        "status": "exploratory post-analysis check; not pre-specified; not independent replication",
        "endpoint": "four: aggregate Sst_2 + Sst_3 + Sst_22 + Sst_25",
        "unit": "donor-level cohort effect estimates; meta-analysis unit is cohort",
        "method": "same REML and modified Hartung-Knapp implementation as analyze_SST_abundance.py",
        "input_effects_file": str(INPUT_EFFECTS),
        "input_effects_sha256": sha256(INPUT_EFFECTS),
        "primary_summary_sha256": sha256(INPUT_SUMMARY),
        "full_data_reproduction": {
            "k": int(full["k"]),
            "OR_REML_mKH": full["OR_REML_mKH"],
            "CI95_low_OR": full["CI95_low_OR"],
            "CI95_high_OR": full["CI95_high_OR"],
            "p_two_sided_mKH": full["p_two_sided_mKH"],
            "matches_primary_summary_within_1e-10": True,
        },
        "leave_one_cohort_out": records,
        "aggregate_sensitivity": {
            "number_of_exclusions": int(len(out)),
            "OR_range": effect_range,
            "all_logORs_negative": all_negative,
            "all_95pct_CIs_below_1": all_below_null,
            "p_range": [p_min, p_max],
        },
        "interpretation": (
            "This is an exploratory robustness check on the same seven source cohorts, "
            "not independent replication. The endpoint estimates relative abundance "
            "captured in the dataset, not histological cell counts."
        ),
        "limitations": [
            "Only seven cohorts are available; leave-one-out results are imprecise and do not remove all cohort-level bias.",
            "The cohort estimates inherit the original donor-level modeling, covariates, measurement and annotation limitations.",
            "PMI was unavailable in the source v2 metadata and was not adjusted.",
            "This checks sensitivity to omitting one cohort, not robustness to alternative models, endpoints, or independent samples.",
        ],
    }
    OUTPUT_JSON.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(out.to_string(index=False))
    print("\nAggregate sensitivity:", json.dumps(summary["aggregate_sensitivity"], ensure_ascii=False))
    print(f"\nWrote {OUTPUT_CSV}")
    print(f"Wrote {OUTPUT_JSON}")


if __name__ == "__main__":
    main()
