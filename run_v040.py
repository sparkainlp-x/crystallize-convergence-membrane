# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Re-run of civilization-membrane v0.4.0 synergy/crystallize/
holographic claims F1-F6 (prereg frozen there before measuring;
see prereg_v0.4.0.md). Writes results_v0.4.0.json."""
import json
import math
import crystallize as civ

PRIMARY = list(range(901, 965))
ROBUST = list(range(1001, 1065))


def evaluate(seeds):
    roles = civ.f1_f3_roles(seeds)
    curve = civ.f2_f6_cascade(seeds)
    holo = civ.f4_holographic(seeds)
    delay = civ.f5_interplanetary(seeds)

    base = roles["baseline"]
    E = {k: math.log(base / v) for k, v in roles.items() if k != "baseline"}
    claims = {}
    claims["F1"] = bool(
        E["triad"] > E["observer"] + E["calibrator"] + E["healer"] + 0.25
        and E["triad"] >= 2.0)
    qs = sorted(curve)
    width_ok = any(
        curve[q] <= 0.20 and any(
            curve[q2] >= 0.80 for q2 in qs if q < q2 <= q + 0.15)
        for q in qs)
    claims["F2"] = bool(width_ok)
    claims["F3"] = bool(
        roles["observer"] >= 0.90 * base
        and 0.25 <= roles["calibrator"] <= 0.80 * base
        and 0.25 <= roles["healer"] <= 0.80 * base
        and roles["triad"] <= 0.15)
    claims["F4"] = bool(
        holo[(0.50, "holo_knowing")] <= 0.20
        and holo[(0.75, "holo_knowing")] <= 0.20
        and holo[(0.75, "fragment_knowing")] >= 0.35
        and holo[(0.75, "holo_unaware")] >= 0.35)
    claims["F5"] = bool(
        delay["plain"] >= 0.30 and delay["predictor"] <= 0.10
        and delay["predictor"] <= 0.35 * delay["plain"])
    # F6 threshold q*
    qstar = None
    for q in qs:
        lo_q = max(0.0, round(q - 0.10, 2))
        hi_q = round(q + 0.10, 2)
        if hi_q in curve and curve[lo_q] <= 0.30 and curve[hi_q] >= 0.80 \
                and 0.05 <= q <= 0.55:
            qstar = q
            break
    monotone = all(curve[qs[i + 1]] >= curve[qs[i]] - 0.02
                   for i in range(len(qs) - 1))
    claims["F6"] = bool(qstar is not None and monotone)

    detail = {
        "roles_median_err": roles,
        "effects_log": E,
        "cascade_curve_q_final": {str(k): v for k, v in curve.items()},
        "qstar_F6": qstar,
        "holo_rmse": {f"{d}_{m}": v for (d, m), v in holo.items()},
        "delay_late_RMS": delay,
    }
    return claims, detail


def exploratory(seeds):
    out = {}
    for d in (4, 8, 20):
        out[f"F5_delay_d{d}"] = civ.f5_interplanetary(seeds[:32], d=d)
    return out


if __name__ == "__main__":
    claims_p, detail_p = evaluate(PRIMARY)
    claims_r, detail_r = evaluate(ROBUST)
    expl = exploratory(PRIMARY)
    result = {"claims_primary": claims_p, "claims_robust": claims_r,
              "detail_primary": detail_p, "detail_robust": detail_r,
              "exploratory": expl}
    print(json.dumps(result, indent=2, default=float))
    with open("results_v0.4.0.json", "w") as f:
        json.dump(result, f, indent=2, default=float)
    print(f"\nv0.4.0: {sum(claims_p.values())}/6 PASS primary, "
          f"{sum(claims_r.values())}/6 robust")
