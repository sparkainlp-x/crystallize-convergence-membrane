# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Post-hoc exploratory follow-up to v0.2.0 (NOT preregistered):
minimal dose for top strategies, convert-mode ranking, hybrid
entropy_hub / nucleation strategies on FRESH seeds 1301-1364.
Appends 'exploratory_posthoc' to results_v0.2.0.json."""
import json
import crystallize as civ

FRESH = list(range(1301, 1365))
TOP = ["entropy", "hub", "lowest_theta", "border", "random",
       "adaptive", "entropy_hub", "nucleation"]


def main():
    out = {}
    out["dose_top_strategies_fresh"] = {
        s: {str(b): civ.external_median(FRESH, q0=0.10, budget=b,
                                        strategy=s)
            for b in (8, 12, 16, 20, 24, 32)} for s in TOP}
    out["convert_ranking_B16_fresh"] = {
        s: civ.external_median(FRESH, q0=0.10, budget=16, strategy=s,
                               mode="convert") for s in civ.STRATEGIES}
    out["convert_ranking_B8_fresh"] = {
        s: civ.external_median(FRESH, q0=0.10, budget=8, strategy=s,
                               mode="convert")
        for s in ("random", "entropy", "hub", "lowest_theta",
                  "entropy_hub", "nucleation", "adaptive")}
    out["timing_entropy_B24_fresh"] = {
        t: civ.external_median(FRESH, q0=0.10, budget=24,
                               strategy="entropy", timing=t)
        for t in ("pulse", "continuous", "periodic", "delayed")}
    out["adversarial_near_threshold_fresh"] = {
        "none_q14": civ.external_median(FRESH, q0=0.14, budget=0),
        "adv_q14_B16": civ.external_median(
            FRESH, q0=0.14, budget=16, strategy="frontier",
            mode="adversarial"),
        "adv_q16_B16": civ.external_median(
            FRESH, q0=0.16, budget=16, strategy="frontier",
            mode="adversarial"),
        "none_q16": civ.external_median(FRESH, q0=0.16, budget=0),
    }
    with open("results_v0.2.0.json") as fh:
        result = json.load(fh)
    result["exploratory_posthoc_fresh_seeds"] = out
    with open("results_v0.2.0.json", "w") as fh:
        json.dump(result, fh, indent=2, default=float)
    for s in TOP:
        print(s, {b: round(v["final_median"], 3)
                  for b, v in out["dose_top_strategies_fresh"][s].items()},
              "reach32", round(out["dose_top_strategies_fresh"][s]["32"]["frac_reach80"], 2))
    print("convert B16", {s: round(v["final_median"], 3)
          for s, v in out["convert_ranking_B16_fresh"].items()})
    print("convert B8", {s: round(v["final_median"], 3)
          for s, v in out["convert_ranking_B8_fresh"].items()})
    print("timing entropy B24", {t: round(v["final_median"], 3)
          for t, v in out["timing_entropy_B24_fresh"].items()})
    print("adversarial", {k: round(v["final_median"], 3)
          for k, v in out["adversarial_near_threshold_fresh"].items()})


if __name__ == "__main__":
    main()
