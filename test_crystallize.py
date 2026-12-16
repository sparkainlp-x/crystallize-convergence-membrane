# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import crystallize as civ

SEEDS = list(range(901, 917))


def test_roles_triad_best():
    r = civ.f1_f3_roles(SEEDS)
    assert r["triad"] < r["calibrator"]
    assert r["triad"] < r["healer"]
    assert r["observer"] >= 0.9 * r["baseline"]


def test_cascade_threshold():
    curve = civ.f2_f6_cascade(SEEDS)
    assert curve[0.20] <= 0.30
    assert curve[0.30] >= 0.80


def test_holographic_recreation():
    h = civ.f4_holographic(SEEDS)
    assert h[(0.75, "holo_knowing")] <= 0.20
    assert h[(0.75, "fragment_knowing")] >= 0.35
    assert h[(0.75, "holo_unaware")] >= 0.35


def test_interplanetary_predictor():
    d = civ.f5_interplanetary(SEEDS)
    assert d["predictor"] <= 0.10
    assert d["plain"] >= 0.30
