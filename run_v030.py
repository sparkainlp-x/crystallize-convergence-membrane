# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import crystallize as civ


def med(seeds, **kw):
    return civ.external_median(seeds, **kw)["final_median"]


def evaluate(seeds):
    seeds = list(seeds)
    conv_hi = med(seeds, budget=16, strategy="highest_theta",
                  mode="convert")
    cal_hi = med(seeds, budget=16, strategy="highest_theta",
                 mode="calibrate")
    conv_front = med(seeds, budget=16, strategy="frontier",
                     mode="convert")
    conv_rand = med(seeds, budget=16, strategy="random", mode="convert")
    ent8 = med(seeds, budget=8, strategy="entropy")
    ent20 = med(seeds, budget=20, strategy="entropy")
    ada20 = med(seeds, budget=20, strategy="adaptive")
    pulse = med(seeds, budget=24, strategy="entropy", timing="pulse")
    delayed = med(seeds, budget=24, strategy="entropy",
                  timing="delayed")
    periodic = med(seeds, budget=24, strategy="entropy",
                   timing="periodic")
    base16 = med(seeds, q0=0.16, budget=0)
    adv16 = med(seeds, q0=0.16, budget=16, strategy="frontier",
                mode="adversarial")
    adv22 = med(seeds, q0=0.22, budget=16, strategy="frontier",
                mode="adversarial")
    coord = med(seeds, budget=32, strategy="multi_coord")
    uncoord = med(seeds, budget=32, strategy="multi_uncoord")
    base = med(seeds, budget=0)
    observe = med(seeds, budget=32, strategy="entropy", mode="observe")
    ent32 = med(seeds, budget=32, strategy="entropy")
    front32 = med(seeds, budget=32, strategy="frontier")
    claims = {
        "K1_mode_x_strategy": (conv_hi >= 0.80 and cal_hi <= 0.30
                               and conv_front <= 0.40
                               and conv_rand >= 0.80),
        "K2_nucleation_dose": (ent8 <= 0.40 and ent20 >= 0.80
                               and ent20 - ada20 >= 0.30),
        "K3_timing_at_threshold_dose": (pulse >= 0.80
                                        and delayed <= 0.40
                                        and periodic <= 0.40),
        "K4_adversarial_threshold": (base16 >= 0.80 and adv16 <= 0.40
                                     and adv22 >= 0.80),
        "K5_coordination_at_scale": (coord >= 0.80 and uncoord <= 0.40
                                     and coord - uncoord >= 0.50),
        "K6_observer_nothing_nucleation": (
            abs(observe - base) <= 0.02 and ent32 >= 0.80
            and front32 <= 0.50),
    }
    return {"convert_highest_theta_B16": conv_hi,
            "calibrate_highest_theta_B16": cal_hi,
            "convert_frontier_B16": conv_front,
            "convert_random_B16": conv_rand,
            "entropy_B8": ent8, "entropy_B20": ent20,
            "adaptive_B20": ada20, "pulse_B24": pulse,
            "delayed_B24": delayed, "periodic_B24": periodic,
            "baseline_q16": base16, "adversarial_q16_B16": adv16,
            "adversarial_q22_B16": adv22,
            "coord_B32": coord, "uncoord_B32": uncoord,
            "baseline": base, "observe_B32": observe,
            "entropy_B32": ent32, "frontier_B32": front32,
            "claims": claims, "pass": sum(claims.values()),
            "total": len(claims)}


if __name__ == "__main__":
    primary = evaluate(range(2101, 2165))
    robust = evaluate(range(2201, 2265))
    print(json.dumps({"primary": primary, "robustness": robust},
                     indent=2))
    with open("results_v0.3.0.json", "w") as f:
        json.dump({"primary": primary, "robustness": robust}, f,
                  indent=2)
