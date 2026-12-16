# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import crystallize as civ

SEEDS = list(range(2101, 2133))


def test_convert_blockers_beats_calibrate_blockers():
    conv = civ.external_median(SEEDS, budget=16,
                               strategy="highest_theta", mode="convert")
    cal = civ.external_median(SEEDS, budget=16,
                              strategy="highest_theta", mode="calibrate")
    assert conv["final_median"] > cal["final_median"] + 0.5


def test_pulse_beats_delayed_at_b24():
    pulse = civ.external_median(SEEDS, budget=24, strategy="entropy",
                                timing="pulse")
    delayed = civ.external_median(SEEDS, budget=24, strategy="entropy",
                                  timing="delayed")
    assert pulse["final_median"] > delayed["final_median"] + 0.5


def test_adversarial_only_near_threshold():
    adv16 = civ.external_median(SEEDS, q0=0.16, budget=16,
                                strategy="frontier", mode="adversarial")
    adv22 = civ.external_median(SEEDS, q0=0.22, budget=16,
                                strategy="frontier", mode="adversarial")
    assert adv22["final_median"] > adv16["final_median"] + 0.5


def test_reach_dose_monotone_entropy():
    reach = [civ.external_median(SEEDS, budget=b, strategy="entropy")
             ["frac_reach80"] for b in (8, 24, 32)]
    assert reach[0] <= reach[1] <= reach[2]
