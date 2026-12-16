<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.3.1 — dose law, corrected statistic: 4/4 PASS

Prereg frozen first (`prereg_v0.3.1.md`). Primary seeds 2301-2364,
robustness 2401-2464 agree on every verdict. **v0.3.0 K2 stays FAIL.**

| Claim | Verdict | Numbers (primary / robustness) |
|---|---|---|
| L1 bimodality at B=20 | PASS | reach80 0.500 / 0.484, frac final <=0.40: 0.484 / 0.516 — near-perfect coin flip; median 0.719 / 0.307 flips, explaining K2 |
| L2 reach dose law | PASS | reach80 B=8/16/20/24/32: 0.016/0.234/0.500/0.688/0.969 ; 0.031/0.281/0.484/0.594/0.938 monotone |
| L3 mean dose law | PASS | entropy B=24 mean 0.768 / 0.693 vs adaptive 0.323 / 0.317 (diff 0.445 / 0.376) |
| L4 pulse reach | PASS | pulse B=24 reach80 0.844 / 0.844 >= continuous 0.688 / 0.594 |

Law: minimal entropy-calibrate dose is a probability, not a cliff
in the median: ~50% ignition at B=20 (7.8% of nodes), ~60-69% at
B=24 continuous, 84% at B=24 pulse, >93% at B=32. Report dose laws
in reach/mean terms at bimodal thresholds.

Classical toy only. Measured. Not claimed.
