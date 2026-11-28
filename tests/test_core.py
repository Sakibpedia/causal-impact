"""Tests for Causal Impact.

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from causal_impact.core import ai_insight, analyze

SAMPLE = {'treated_pre': [10, 11, 10], 'treated_post': [15, 16, 15], 'control_pre': [10, 10, 11], 'control_post': [11, 10, 11]}


def test_analyze_returns_a_dictionary():
    result = analyze(SAMPLE)
    assert isinstance(result, dict)
    assert result


def test_insight_is_readable():
    result = analyze(SAMPLE)
    insight = ai_insight(result)
    assert "AI analyst" in insight
    assert len(insight) > 20
