<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.3.0 — corrected external-agent laws: 5/6 PASS

Prereg frozen first (`prereg_v0.3.0.md`). Primary seeds 2101-2164,
robustness 2201-2264. **v0.2.0 G1/G2/G4/G5/G6/G7 stay FAIL; no old
threshold moved.** Classical toy, metaphor, non-claims as README.

| Claim | Verdict | Numbers (primary / robustness median final) |
|---|---|---|
| K1 mode x strategy | PASS | convert blockers 1.000, calibrate blockers 0.109, convert frontier 0.219, convert random 1.000 (robustness same pattern) |
| K2 nucleation dose | **FAIL** | entropy B=8 0.148, B=20 0.293 (< 0.80 bar), adaptive B=20 0.234; robustness entropy B=20 1.000 — median at threshold dose is bimodal/seed-sensitive |
| K3 timing at threshold dose | PASS | pulse B=24 1.000, delayed 0.188, periodic 0.205 |
| K4 adversarial threshold | PASS | q0=0.16 baseline 1.000 -> adversarial 0.207; q0=0.22 adversarial 1.000 immune |
| K5 coordination at scale | PASS | coordinated B=32 1.000 vs uncoordinated 0.152 |
| K6 observer nothing + nucleation | PASS | observe = baseline 0.109 exactly; entropy B=32 1.000; frontier B=32 0.299 |

## K2 FAIL analysis (kept, no bar moved)
Entropy calibrate B=20 sits exactly at the ignition dose: outcomes
are bimodal (ignite to ~1.0 or stall ~0.2), so the median flips
between seed sets (0.293 primary, 1.000 robustness; post-hoc v0.2.0
fresh seeds also gave median 1.000). A median claim at a bimodal
threshold dose is the wrong statistic. Corrected dose law must be
stated in reach-fraction / mean terms and/or at B=24 — preregistered
separately as v0.3.1, K2 stays FAIL.

Measured. Not claimed.
