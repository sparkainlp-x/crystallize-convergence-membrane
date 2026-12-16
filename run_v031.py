# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
import crystallize as civ


def evaluate(seeds):
    seeds = list(seeds)
    dose = {b: civ.external_median(seeds, budget=b, strategy="entropy")
            for b in (8, 16, 20, 24, 32)}
    finals20 = [civ.external_run(s, budget=20, strategy="entropy")["final"]
                for s in seeds]
    frac_low = float(np.mean([f <= 0.40 for f in finals20]))
    ada24 = civ.external_median(seeds, budget=24, strategy="adaptive")
    pulse24 = civ.external_median(seeds, budget=24, strategy="entropy",
                                  timing="pulse")
    reach = {b: dose[b]["frac_reach80"] for b in dose}
    claims = {
        "L1_bimodality_B20": (0.25 <= reach[20] <= 0.75
                              and frac_low >= 0.25),
        "L2_reach_dose_law": (reach[8] <= 0.10 and reach[24] >= 0.55
                              and all(reach[a] <= reach[b] for a, b in
                                      zip((8, 16, 20, 24),
                                          (16, 20, 24, 32)))),
        "L3_mean_dose_law": (dose[24]["final_mean"] >= 0.65
                             and dose[24]["final_mean"]
                             - ada24["final_mean"] >= 0.30),
        "L4_pulse_reach": (pulse24["frac_reach80"] >= reach[24]
                           and pulse24["frac_reach80"] >= 0.65),
    }
    return {"entropy_dose": {str(b): dose[b] for b in dose},
            "frac_final_le_040_B20": frac_low,
            "adaptive_B24": ada24, "pulse_B24": pulse24,
            "claims": claims, "pass": sum(claims.values()),
            "total": len(claims)}


if __name__ == "__main__":
    primary = evaluate(range(2301, 2365))
    robust = evaluate(range(2401, 2465))
    print(json.dumps({"primary": primary, "robustness": robust},
                     indent=2))
    with open("results_v0.3.1.json", "w") as f:
        json.dump({"primary": primary, "robustness": robust}, f,
                  indent=2)
