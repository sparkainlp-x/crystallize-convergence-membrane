# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from crystallize import reward_median, reward_run

SEEDS = list(range(3101, 3117))


def test_reward_run_bounds():
    r = reward_run(3101, reward="diversity")
    assert 0.0 <= r["final"] <= 1.0
    assert r["spent"] == 24
    assert 0.0 <= r["proxy_rate"] <= 1.0


def test_hacking_proxy_perfect_final_low():
    hack = reward_median(SEEDS, "hacking_immediate")
    intr = reward_median(SEEDS, "intrinsic_entropy")
    assert hack["proxy_rate_mean"] > intr["proxy_rate_mean"]
    assert hack["final_mean"] < intr["final_mean"]


def test_shared_beats_individual_small():
    shared = reward_median(SEEDS, "shared_team")
    indiv = reward_median(SEEDS, "individual")
    assert shared["final_mean"] > indiv["final_mean"] + 0.2
