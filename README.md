<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# crystallize-convergence-membrane

Triad synergy, crystallize threshold, holographic recreation, and
interplanetary-delay convergence in a classical membrane toy:
observer + calibrator + healer roles, a threshold cascade of
self-knowing carriers, whole-pattern (holographic) vs fragment
encoding under node destruction, and delayed feedback with a
context/predictor controller.

## Provenance (read first)

This is a **standalone extraction of civilization-membrane v0.4.0**
(main `eb19edfd`). Claims F1–F6 were **preregistered there — frozen
before measuring — and measured there**; they were **not newly
preregistered for this extraction**. The v0.4.0 model code is reused
verbatim from `civilization.py` (plus `N = 128`), and
`prereg_v0.4.0.md` / `results_v0.4.0.md` are reproduced verbatim
below an extraction note, so re-running here reproduces the original
numbers exactly. Earlier civilization-membrane versions (v0.1.0–
v0.3.0, including their FAILs) stay in that repo; no threshold from
them is moved here.

## Measured (civilization-membrane v0.4.0): 6/6 PASS

Primary seeds 901–964, robustness 1001–1064 agree on every verdict;
prereg frozen before measuring.

- **F1 Triad synergy superadditive.** Log-effects: observer 0.000,
  calibrator 0.454, healer 1.012 (singles sum 1.466); full triad
  **3.546** (> sum + 0.25, ≥ 2.0). Median err: baseline 1.002,
  calibrator 0.636, healer 0.364, triad **0.029**. No pair matches
  the triad (cal+heal 0.160, obs+heal 0.364, obs+cal 0.558):
  observer needs calibrator to act on what it sees; calibrator needs
  observer to reweight targeted instead of heuristic; healer needs
  consensus cleaned before actuating.
- **F2/F6 Crystallize threshold.** Cascade final crystallized
  fraction jumps **0.199 at seed/self-knowing fraction q0 = 0.20 →
  1.000 at q0 = 0.22** (transition width 0.02 ≤ 0.15; curve
  monotone). Below ~22% self-knowing carriers remain isolated
  islands; above, the whole membrane crystallizes.
- **F4 Holographic recreation.** Holographic + self-knowing RMSE
  0.060 at 50% node destruction, **0.090 at 75%**; fragment +
  knowing 0.700 and holographic + unaware 0.507 at 75% —
  holography necessary, self-knowing necessary.
- **F5 Interplanetary delay.** Delay d = 12, gain k = 0.20: plain
  delayed feedback unstable (does not converge); context/predictor
  controller (stores its own kick history, predicts current state)
  late RMS **0.037**. Exploratory: predictor value appears only
  past kc(d) (d = 4 plain RMS 0.026, predictor unneeded).

Honest caveats (from `results_v0.4.0.md`): observer-alone effect is
exactly 0 by construction (no actuation channel) — that tests the
architecture definition, not nature. Plain delayed feedback diverges
exponentially (no saturation term), so its RMS magnitude is not
meaningful, only non-convergence. Cascade threshold location is set
by the θ ~ U(0.2, 0.6) minimum; the sharpness (width 0.02) is the
measured content. Superadditivity here is in log-error at fixed
horizon for this complementary-role architecture; it does not
overturn the generational superadditivity FAIL in its own model.

## Non-claims (explicit)

Classical toy simulation only. Metaphor. **No claim about real
planets, real history, real trauma or healing in people,
consciousness, infinity, or proof that reality is a simulation**
(that argument is unfalsifiable in this toy; simulable patterns are
evidence about the toy, not about base reality). "Holographic" here
means only: each node stores a noisy copy of the whole pattern
vector (self-similar encoding), vs a fragment encoding where each
node stores one coordinate. "Crystallize" means only: an abrupt
lock transition in the toy. "Interplanetary" means only: a long
feedback delay (d = 12 steps) in the toy.

## Run

```
python3 run_v040.py        # re-runs F1-F6, writes results_v0.4.0.json
python3 -m pytest -q       # tests
```

Requires Python 3 + NumPy (pytest for tests).

Files: `crystallize.py` (model, v0.4.0 code verbatim),
`run_v040.py`, `test_crystallize.py`, `prereg_v0.4.0.md`,
`results_v0.4.0.md`, `results_v0.4.0.json`, `LICENSE` (AGPL-3.0).

Measured. Not claimed.

## v0.2.0 external-agent calibration execution (1/7 prereg PASS)

External agents (outside calibrators/healers/observers with a
node-intervention budget) injected into a spatial crystallize
membrane (16×16 torus + shortcuts, q0=0.10 sub-threshold).
Prereg `prereg_v0.2.0.md` frozen before measuring; primary
1101–1164, robustness 1201–1264 agree: **G3 mode ordering PASS**
(convert ≥ calibrate ≥ observe = nothing); G1/G2/G4/G5/G6/G7 FAIL
kept — adaptive frontier targeting at 6.25% dose does not ignite
(final 0.203), q* lowers only 0.16→0.14, adversarial B=16 cannot
stop an above-threshold cascade (q0=0.22 final 1.000).

Exploratory + post-hoc fresh-seed findings (`results_v0.2.0.md`):
**scattered nucleation beats frontier concentration.** Entropy-guided
and hub targeting crystallize at B=32 (median 1.000, reach-80% 0.91,
t80 12); entropy/nucleation minimal calibrate dose B=20 (7.8%);
convert scattered blockers B=16 median 1.000 while calibrating
blockers is pure waste; pulse/continuous early ≫ periodic/delayed
at threshold dose; coordinated multi-agent B=32 median 1.000 vs
uncoordinated duplicate targeting 0.152; adversarial suppression
works only near threshold (q0=0.16: 1.000→0.203). Observer alone
still does exactly nothing. Classical toy only, metaphor, explicit
non-claims above retained.

Run: `python3 run_v020.py` (claims + ranking),
`python3 run_v020_exploratory.py` (post-hoc fresh seeds).
Files added: `prereg_v0.2.0.md`, `results_v0.2.0.md`,
`results_v0.2.0.json`, `run_v020.py`, `run_v020_exploratory.py`,
`test_crystallize_v020.py`; external-agent model appended to
`crystallize.py`.

## v0.3.0/v0.3.1 corrected external-agent laws (5/6 + 4/4)

Preregs frozen first; v0.2.0 FAILs stay FAIL. v0.3.0 (primary
2101-2164, robustness 2201-2264): mode x strategy law (convert
blockers 1.000, calibrate blockers 0.109, convert frontier 0.219,
convert random 1.000), timing at threshold dose (pulse 1.000 vs
delayed 0.188/periodic 0.205), adversarial threshold law (q0=0.16
suppressed 1.000->0.207, q0=0.22 immune 1.000), coordination at
scale (B=32: 1.000 vs 0.152), observer exactly nothing, entropy
B=32 1.000 vs frontier 0.299 — all PASS. K2 nucleation-dose median
claim FAIL kept: entropy B=20 median 0.293 primary vs 1.000
robustness. v0.3.1 (fresh 2301-2364/2401-2464) 4/4 PASS: B=20 is
bimodal coin-flip (reach80 0.50/0.48, stall 0.48/0.52), reach dose
law monotone (B=8..32 reach 0.02->0.97), mean B=24 0.77/0.69 vs
adaptive 0.32, pulse reach 0.844. Dose is an ignition probability:
~50% at B=20, 84% pulse B=24, >93% B=32. Run `run_v030.py`,
`run_v031.py`; files `prereg/results_v0.3.0.*`,
`prereg/results_v0.3.1.*`, `test_crystallize_v030.py`.

## v0.5.0 reward mechanisms for external / super agents (6/8 PASS)

Prereg `prereg_v0.5.0.md` frozen first; primary 3101-3164,
robustness 3201-3264 agree on every verdict. Greedy proxy-reward
maximisation (not learned RL): diversity/independence reward beats
conformity (+0.389 mean), intrinsic entropy curiosity beats
extrinsic-immediate reward (+0.588), shared team reward beats
individual (+0.789, largest effect), many weak scattered agents
(strength 0.25) beat one super concentrated agent (strength 0.50)
by +0.396, incentive dose reach80 monotone 0.000->0.891 (B=8..32).
Reward hacking divergence PASS: immediate-success proxy_rate 1.000
with final mean 0.214, reach80 0.000 — proxy success
anti-correlates with true crystallize. FAILs kept: R4 delayed
reward identical by design flaw (budget spent in 6 steps, 10-step
staleness never binds; exploratory stale-front blindness actually
helps), R8 nucleation shaping good but not near-best (0.658 vs
intrinsic 0.802). Exploratory fresh seeds: hybrid
intrinsic+diversity+nucleation reward mean 0.889/reach80 0.844 is
best design found; super agent wins only as global blocker
targeting with convert. Best design: shared team reward, hybrid
curiosity/diversity/nucleation score, scattered territories,
B>=24-32, early; never reward immediate success or conformity.
Classical toy only, metaphor, non-claims above retained.
Run `python3 run_v050.py`; files `prereg/results_v0.5.0.*`,
`run_v050.py`, `test_crystallize_v050.py`.
