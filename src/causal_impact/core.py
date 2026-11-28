"""Analytics engine for Causal Impact.

AI-assisted economics and econometrics tooling.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import statistics
from typing import Any


def analyze(data: dict[str, Any]) -> dict[str, Any]:
    """Analyse the supplied economic data and return structured results."""
    pre_t = statistics.fmean(data["treated_pre"])
    post_t = statistics.fmean(data["treated_post"])
    pre_c = statistics.fmean(data["control_pre"])
    post_c = statistics.fmean(data["control_post"])
    did = (post_t - pre_t) - (post_c - pre_c)
    pre_gap = pre_t - pre_c
    return {"did_estimate": round(did, 4), "pre_trend_gap": round(pre_gap, 4),
            "parallel_trend_risk": "low" if abs(pre_gap) < abs(did) else "high",
            "interpretation": "treatment effect" if did > 0 else "no positive effect"}


def ai_insight(result: dict[str, Any]) -> str:
    """Return a plain-language interpretation of the analysis."""
    risk = result["parallel_trend_risk"]
    return (f"AI analyst: difference-in-differences estimate is {result['did_estimate']}; "
            f"parallel-trend risk is {risk}.")
