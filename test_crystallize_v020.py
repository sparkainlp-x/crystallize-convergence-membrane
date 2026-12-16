# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import crystallize as civ

SEEDS = list(range(1101, 1133))


def test_observe_does_nothing():
    none = civ.external_median(SEEDS, q0=0.10, budget=0)
    obs = civ.external_median(SEEDS, q0=0.10, budget=16,
                              strategy="adaptive", mode="observe")
    assert abs(obs["final_median"] - none["final_median"]) <= 0.02


def test_entropy_beats_adaptive_at_b32():
    ent = civ.external_median(SEEDS, q0=0.10, budget=32,
                              strategy="entropy")
    ada = civ.external_median(SEEDS, q0=0.10, budget=32,
                              strategy="adaptive")
    assert ent["final_median"] > ada["final_median"] + 0.3


def test_calibrating_blockers_wasted():
    hi = civ.external_median(SEEDS, q0=0.10, budget=32,
                             strategy="highest_theta")
    assert hi["final_median"] <= 0.20


def test_coordination_beats_uncoordinated():
    coord = civ.external_median(SEEDS, q0=0.10, budget=32,
                                strategy="multi_coord")
    uncoord = civ.external_median(SEEDS, q0=0.10, budget=32,
                                  strategy="multi_uncoord")
    assert coord["final_mean"] > uncoord["final_mean"] + 0.3


def test_convert_scattered_beats_frontier():
    rnd = civ.external_median(SEEDS, q0=0.10, budget=16,
                              strategy="random", mode="convert")
    fro = civ.external_median(SEEDS, q0=0.10, budget=16,
                              strategy="frontier", mode="convert")
    assert rnd["final_median"] > fro["final_median"] + 0.3
