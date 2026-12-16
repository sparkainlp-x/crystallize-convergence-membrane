# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v0.5.0 reward mechanisms: claims R1-R8 (prereg_v0.5.0.md frozen)."""
import json

from crystallize import REWARD_CONDITIONS, reward_median

PRIMARY = list(range(3101, 3165))
ROBUST = list(range(3201, 3265))


def evaluate(seeds):
    cond = {name: reward_median(seeds, name)
            for name in REWARD_CONDITIONS}
    dose = {b: reward_median(seeds, "diversity", budget=b)
            for b in (8, 16, 24, 32)}
    m = lambda n: cond[n]["final_mean"]
    claims = {
        "R1_diversity_beats_conformity":
            m("diversity") >= m("conformity") + 0.20,
        "R2_hacking_divergence":
            m("hacking_immediate") <= m("conformity") + 0.05
            and cond["hacking_immediate"]["proxy_rate_mean"]
            > cond["diversity"]["proxy_rate_mean"],
        "R3_intrinsic_beats_extrinsic_immediate":
            m("intrinsic_entropy") >= m("hacking_immediate") + 0.20,
        "R4_delayed_reward_hurts":
            m("delayed_diversity") <= m("diversity") - 0.10,
        "R5_shared_beats_individual":
            m("shared_team") >= m("individual") + 0.20,
        "R6_weak_scattered_beats_super_concentrated":
            m("weak_scattered") >= m("super_concentrated") + 0.30,
        "R7_incentive_dose_law":
            all(dose[b]["frac_reach80"] <= dose[b2]["frac_reach80"]
                for b, b2 in zip((8, 16, 24), (16, 24, 32)))
            and dose[32]["frac_reach80"]
            >= dose[8]["frac_reach80"] + 0.50,
        "R8_nucleation_shaping_near_best":
            m("nucleation_shaped") >= m("intrinsic_entropy") - 0.05
            and m("nucleation_shaped") >= m("conformity") + 0.20,
    }
    return {"conditions": cond,
            "dose_diversity": {str(k): v for k, v in dose.items()},
            "claims": claims,
            "pass_count": int(sum(claims.values()))}


if __name__ == "__main__":
    out = {"primary_seeds": "3101-3164",
           "robustness_seeds": "3201-3264",
           "primary": evaluate(PRIMARY),
           "robustness": evaluate(ROBUST)}
    with open("results_v0.5.0.json", "w") as f:
        json.dump(out, f, indent=2)
    for label in ("primary", "robustness"):
        r = out[label]
        print(label, "PASS", r["pass_count"], "/8")
        for name, c in r["conditions"].items():
            print(f"  {name:24s} mean={c['final_mean']:.3f} "
                  f"med={c['final_median']:.3f} "
                  f"reach80={c['frac_reach80']:.3f} "
                  f"proxy={c['proxy_rate_mean']:.3f} "
                  f"t80={c['t80_median_reachers']}")
        print("  dose diversity reach80:",
              {b: round(v["frac_reach80"], 3)
               for b, v in r["dose_diversity"].items()})
        for k, v in r["claims"].items():
            print(" ", k, "PASS" if v else "FAIL")
