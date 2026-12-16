# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v0.2.0 external-agent calibration execution (prereg_v0.2.0.md
frozen before measuring). Writes results_v0.2.0.json."""
import json
import crystallize as civ

PRIMARY = list(range(1101, 1165))
ROBUST = list(range(1201, 1265))
DOSES = [0, 4, 8, 12, 16, 24, 32, 48]
Q0S = [round(0.02 * i, 2) for i in range(1, 16)]


def med(seeds, **kw):
    return civ.external_median(seeds, **kw)


def evaluate(seeds, full=False):
    cfg = {}
    cfg["none_q10"] = med(seeds, q0=0.10, budget=0)
    for strat in ("adaptive", "random", "frontier",
                  "multi_coord", "multi_uncoord"):
        cfg[f"{strat}_B16"] = med(seeds, q0=0.10, budget=16,
                                   strategy=strat)
    cfg["convert_adaptive_B16"] = med(seeds, q0=0.10, budget=16,
                                      strategy="adaptive",
                                      mode="convert")
    cfg["observe_adaptive_B16"] = med(seeds, q0=0.10, budget=16,
                                      strategy="adaptive",
                                      mode="observe")
    for timing in ("pulse", "periodic", "delayed"):
        cfg[f"adaptive_{timing}"] = med(seeds, q0=0.10, budget=16,
                                        strategy="adaptive",
                                        timing=timing)
    cfg["none_q22"] = med(seeds, q0=0.22, budget=0)
    cfg["adversarial_q22_B16"] = med(seeds, q0=0.22, budget=16,
                                     strategy="frontier",
                                     mode="adversarial")
    dose = {strat: {str(b): med(seeds, q0=0.10, budget=b,
                                 strategy=strat)
                    for b in DOSES}
            for strat in ("adaptive", "random")}
    q0curve = {
        "none": {str(q): med(seeds, q0=q, budget=0) for q in Q0S},
        "adaptive_B16": {str(q): med(seeds, q0=q, budget=16,
                                     strategy="adaptive")
                         for q in Q0S},
    }

    def qstar(curve):
        for q in Q0S:
            if curve[str(q)]["final_median"] >= 0.80:
                return q
        return None

    qs_none, qs_ad = qstar(q0curve["none"]), qstar(q0curve["adaptive_B16"])
    f = {k: v["final_median"] for k, v in cfg.items()}
    claims = {}
    claims["G1"] = bool(
        f["adaptive_B16"] >= 0.80 and f["none_q10"] <= 0.30
        and qs_none is not None and qs_ad is not None
        and qs_ad <= qs_none - 0.08)
    claims["G2"] = bool(
        f["adaptive_B16"] >= f["random_B16"] + 0.30
        and f["frontier_B16"] >= f["random_B16"] + 0.15)
    claims["G3"] = bool(
        f["convert_adaptive_B16"] >= f["adaptive_B16"]
        >= f["observe_adaptive_B16"]
        and abs(f["observe_adaptive_B16"] - f["none_q10"]) <= 0.02)
    claims["G4"] = bool(
        f["adaptive_delayed"] <= f["adaptive_B16"] - 0.15
        and f["adaptive_B16"] >= f["adaptive_pulse"] - 0.05)
    claims["G5"] = bool(
        f["multi_coord_B16"] >= f["multi_uncoord_B16"] + 0.10)
    claims["G6"] = bool(
        f["adversarial_q22_B16"] <= f["none_q22"] - 0.30)
    ad_min = next((b for b in DOSES
                   if dose["adaptive"][str(b)]["final_median"] >= 0.80),
                  None)
    rand_min = next((b for b in DOSES
                     if dose["random"][str(b)]["final_median"] >= 0.80),
                    None)
    claims["G7"] = bool(
        ad_min is not None and ad_min <= 16
        and dose["random"]["16"]["final_median"] < 0.80)
    detail = {"configs": cfg, "dose_sweep_q10": dose,
              "q0_curve": q0curve, "qstar_none": qs_none,
              "qstar_adaptive_B16": qs_ad,
              "minimal_dose_adaptive": ad_min,
              "minimal_dose_random": rand_min}
    if full:
        ranking = {s: med(seeds, q0=0.10, budget=16, strategy=s)
                   for s in civ.STRATEGIES}
        ranking_B32 = {s: med(seeds, q0=0.10, budget=32, strategy=s)
                       for s in civ.STRATEGIES}
        detail["strategy_ranking_B16"] = ranking
        detail["strategy_ranking_B32"] = ranking_B32
        detail["exploratory"] = {
            "convert_random_B16": med(seeds, q0=0.10, budget=16,
                                      strategy="random",
                                      mode="convert"),
            "convert_adaptive_B32": med(seeds, q0=0.10, budget=32,
                                        strategy="adaptive",
                                        mode="convert"),
            "adaptive_q14_B16": med(seeds, q0=0.14, budget=16,
                                    strategy="adaptive"),
            "adaptive_q18_B16": med(seeds, q0=0.18, budget=16,
                                    strategy="adaptive"),
            "none_q18": med(seeds, q0=0.18, budget=0),
            "none_q30": med(seeds, q0=0.30, budget=0),
        }
    return claims, detail


if __name__ == "__main__":
    claims_p, detail_p = evaluate(PRIMARY, full=True)
    claims_r, detail_r = evaluate(ROBUST, full=False)
    result = {"claims_primary": claims_p, "claims_robust": claims_r,
              "detail_primary": detail_p, "detail_robust": detail_r}
    with open("results_v0.2.0.json", "w") as fh:
        json.dump(result, fh, indent=2, default=float)
    print(json.dumps({"claims_primary": claims_p,
                      "claims_robust": claims_r}, indent=2))
    print(f"\nv0.2.0: {sum(claims_p.values())}/7 PASS primary, "
          f"{sum(claims_r.values())}/7 robust")
