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
