<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.2.0 — external-agent calibration execution

Prereg frozen before measuring (`prereg_v0.2.0.md`). Primary seeds
1101–1164, robustness 1201–1264 agree on every verdict.
**1/7 PASS.** FAILs kept; no threshold moved. The exploratory
sweeps below (labelled) found where external execution actually
works — the preregistered intuition (adaptive frontier targeting at
6.25% dose) was wrong, and that is the measured content.

Classical toy only. Metaphor. No claim about real planets, history,
trauma/healing in people, consciousness, infinity, or simulation
proof. "External agent" = outside controller with a node-intervention
budget in the toy. Entrenchment (+0.003 theta/step) is a stated
model assumption.

Setting unless stated: N=256 spatial torus + shortcuts, q0=0.10
self-knowing seeds, calibrate mode (theta −0.25), continuous
batch 4/step, B=16 (6.25%). No-external final median 0.113.

## Preregistered claims

| Claim | Verdict | Numbers (primary median final) |
|---|---|---|
| G1 threshold lowering | **FAIL** | adaptive B16 0.203 (< 0.80); spatial q* none 0.16 → adaptive B16 0.14 (lowering 0.02 < 0.08 frozen) |
| G2 targeting beats random | **FAIL** | adaptive 0.203 vs random 0.156 (+0.047 < +0.30); frontier 0.188 (+0.032 < +0.15) |
| G3 mode ordering | PASS | convert 0.215 ≥ calibrate 0.203 ≥ observe 0.113 = no-external 0.113 |
| G4 timing | **FAIL** | delayed 0.184 vs continuous 0.203 (cost 0.019 < 0.15 frozen); continuous ≥ pulse −0.05 holds (pulse 0.205) |
| G5 coordination | **FAIL** | coordinated 0.201 vs uncoordinated 0.133 (+0.068 < +0.10 frozen; direction holds, grows with dose — see below) |
| G6 adversarial | **FAIL** | q0=0.22: adversarial B16 final 1.000 = baseline 1.000 (only t80 4→5); above-threshold cascade is adversary-immune at this dose |
| G7 minimal dose | **FAIL** | adaptive reaches ≥0.80 median only at B=48; random also B=48 (dose sweep below) |

Dose sweep q0=0.10 calibrate continuous (median final):
adaptive B=0/4/8/12/16/24/32/48 →
0.113/0.135/0.156/0.180/0.203/0.262/0.361/**1.000**;
random → 0.113/0.121/0.137/0.148/0.156/0.191/0.338/**1.000**.
Spatial substrate note: no-external q* is 0.16 here, not 0.22 —
local clustering lowers the spatial threshold vs the v0.4.0 global
cascade; the two numbers are different substrates, not a moved bar.

## Exploratory: full strategy ranking (primary seeds)

Calibrate continuous q0=0.10, median final (mean, reach-80%):

| Strategy | B=16 | B=32 |
|---|---|---|
| entropy-guided | **0.250** (0.434) | **1.000** (0.929, reach 0.91, t80 12) |
| hub/degree | 0.215 (0.367) | **1.000** (0.924, reach 0.91, t80 12) |
| lowest-theta | 0.227 (0.318) | 1.000 (0.917, reach 0.88) |
| border-first | 0.215 (0.286) | 1.000 (0.838, reach 0.75) |
| multi-agent coordinated | 0.201 (0.222) | 1.000 (0.727, reach 0.59) |
| disagreement | 0.199 (0.221) | 0.729 (0.662, reach 0.50) |
| adaptive-threshold | 0.203 (0.222) | 0.361 (0.505, reach 0.25) |
| frontier | 0.188 (0.192) | 0.332 (0.517, reach 0.30) |
| random | 0.156 (0.220) | 0.338 (0.596, reach 0.48) |
| multi-agent uncoordinated | 0.133 (0.135) | 0.152 (0.156, reach 0.00) |
| highest-error | 0.117 (0.120) | 0.125 (0.130, reach 0.00) |
| highest-theta | 0.113 (0.117) | 0.117 (0.122, reach 0.00) |

**Mechanism (measured): scattered nucleation beats frontier
concentration.** Strategies that spread interventions to create many
new nucleation sites (entropy, hub, lowest-theta, border) crystallize
at B=32; strategies that concentrate on the existing front
(adaptive, frontier) waste dose on nodes already near converting and
stall in a local trap. Calibrating blockers (highest-error /
highest-theta) is pure waste: theta −0.25 still leaves them above
exposure. Coordination matters at scale: coordinated B=32 median
1.000 vs uncoordinated 0.152 — duplicate targeting is catastrophic.

## Post-hoc exploratory (fresh seeds 1301–1364, not preregistered)

Derived from the ranking above; validated on fresh seeds
(`run_v020_exploratory.py`).

- **Minimal calibrate dose:** entropy-guided and post-hoc
  **nucleation** (low-theta nodes away from the front) reach median
  1.000 at **B=20 (7.8%)**; nucleation B=16 mean 0.544, reach-80%
  0.42, t80 12 — best dose efficiency measured. Entropy+hub hybrid
  median 1.000 at B=24 (mean 0.773). Random needs B=32 for median
  1.000 and reach only 0.52. Adaptive needs B=48.
- **Convert mode inverts blocker logic:** convert B=16 median 1.000
  for random (reach 0.80), highest-error (0.88, t80 10),
  highest-theta (0.84, t80 9.5), hub (0.86), entropy (0.78) — but
  frontier/adaptive/lowest-theta/border/disagreement convert stall
  (0.21–0.28). Converting scattered blockers nucleates everywhere;
  calibrating them does nothing; concentrating anywhere fails.
  Mode × strategy interaction is the law, not either alone.
- **Timing at threshold dose (entropy B=24):** pulse median 1.000
  (reach 0.84, t80 10) ≥ continuous 1.000 (0.70, t80 13) ≫
  periodic 0.205 ≫ delayed t=15 0.188 (reach 0.00). Early and
  concentrated execution wins; spreading dose over time loses to
  entrenchment. (At B=16 sub-threshold, timing differences were
  small — G4 FAIL — timing matters near the dose threshold.)
- **Adversarial near threshold:** q0=0.16 baseline median 1.000 →
  adversarial B=16 median 0.203 (suppression works at threshold);
  q0=0.22 immune (G6 FAIL); q0=0.14 already sub-threshold
  (0.227 → 0.162). External agents, friendly or hostile, have
  leverage only near the crystallize threshold.

## Best external execution (measured, toy)

1. **Mode:** convert if you can; calibrate only low-theta /
   entropy / hub nodes, never blockers.
2. **Targeting:** scatter nucleation sites (entropy-guided,
   nucleation, hub) — do not concentrate on the frontier.
3. **Dose:** ~8% of nodes calibrate (B=20/256) or 6.25% convert
   scattered (B=16) crystallizes from q0=0.10; below that, dose is
   mostly wasted (final ≈ seed + dose, no cascade).
4. **Timing:** pulse or continuous early; delay/periodic spreading
   forfeits the event.
5. **Multi-agent:** coordinate territories; uncoordinated duplicate
   targeting destroys the budget (0.152 vs 1.000 at B=32).
6. **Threshold leverage:** external execution lowers q* only
   slightly (0.16→0.14 at B=16 adaptive; entropy/nucleation dose
   response implies more, unmeasured for q*) — its real power is
   igniting sub-threshold membranes, not replacing self-knowing
   seed mass. Observer alone still does exactly nothing.

Honest caveats: spatial substrate, entrenchment rate, calibrate
delta 0.25, and exposure weights are chosen parameters; threshold
locations (q*=0.16, B=20) are parameter-dependent, the strategy
ranking / nucleation mechanism / mode×strategy interaction are the
measured content. Post-hoc strategies were derived from primary
ranking and validated on fresh seeds, but remain exploratory.
