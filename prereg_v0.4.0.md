<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

<!--
EXTRACTION NOTE (crystallize-convergence-membrane): the preregistration below is
reproduced verbatim from civilization-membrane v0.4.0 (main eb19edfd),
where claims F1-F6 were frozen before measuring and measured. It was
NOT newly preregistered for this standalone extraction.
-->


# Preregistration v0.4.0 — healing agents, observer/calibrator synergy,
# crystallize events, interplanetary upgrade (frozen before measuring)

Classical toy simulation only. Metaphor. **No claim about real planets,
real history, real trauma/healing in people, consciousness, infinity,
or proof that reality is a simulation** (unfalsifiable here; explicit
non-claim retained). "Holographic" here means only: each node stores a
noisy copy of the whole pattern vector (self-similar encoding), vs a
fragment encoding where each node stores one coordinate. "Crystallize"
means only: an abrupt lock transition in the toy. No threshold from
v0.1.0–v0.3.0 is moved; earlier FAILs stay FAIL. Generational
superadditivity failed before, so F1 is an honest test, not assumed.

Fresh seeds: primary 901-964, robustness 1001-1064 (64 paired each).
Medians across seeds unless stated. N=128 agents unless stated.

## Model primitives

- **Observer**: measures channel disagreement / identifies the healthy
  channel against a carried reference; no actuation by itself.
- **Calibrator**: reweights 3 cultural channels (biases 0,0,1; healthy
  majority, one trauma channel). Alone it uses disagreement heuristic
  (downweight channels far from consensus, eta=0.05) plus weak
  actuation kappa=0.01 toward consensus. With observer it reweights
  targeted toward the identified healthy channels (eta=0.20).
- **Healer (anchor carrier)**: actuates toward consensus with
  alpha=0.05/step. Alone consensus starts at 1/3 (trauma channel
  included), so it plateaus partial.
- **Self-knowing**: agent carries flipped healthy reference and knows
  its own bias (can subtract it / broadcast healthy reference).
- **Planets**: nodes grouped in regions; interplanetary links carry
  long delay d=12 steps (vs local d<=4 in earlier versions).

## Claims

- **F1 Synergy superadditivity (honest test).** Role ablation, x0~N(1,0.25),
  channels bias (0,0,1)+noise sigma=0.03, w uniform, horizon 60 steps.
  Conditions: baseline, observer only, calibrator only, healer only,
  full triad. Effect E = log(median err_baseline / median err_cond)
  (log scale avoids ceiling artifact). PASS iff
  E_triad > E_obs + E_cal + E_heal + 0.25 (superadditive by a margin),
  and E_triad >= 2.0.
- **F2 Crystallize threshold (sharp transition).** Cascade: N=256,
  heterogeneous adoption thresholds theta_i ~ U(0.2,0.6); agent
  crystallizes (locks healthy) when global crystallized fraction
  exceeds theta_i; iterate to fixed point. Sweep initial crystallized
  (seed) fraction q0 in 0.00..0.60 step 0.02. PASS iff final
  crystallized fraction goes from <=0.20 at some q0 to >=0.80 at a
  q0 at most 0.15 higher (sharp width), i.e. a threshold exists with
  transition width <= 0.15 in q0.
- **F3 Role necessity ordering.** Same ablation as F1. PASS iff
  observer-only median err >= 0.90x baseline (observer alone does
  ~nothing), calibrator-only median err <= 0.80x baseline but
  >= 0.25 (partial), healer-only median err <= 0.80x baseline but
  >= 0.25 (partial), and triad median err <= 0.15 (full).
- **F4 Holographic fragment recreation.** Pattern p in R^32, p~N(0,1).
  N=128 nodes. Holographic: each node stores p + common bias b=0.5
  (all coords) + noise sigma=0.5. Fragment: each node stores only
  coordinate (i mod 32), same bias+noise. Destroy 50% and 75% of
  nodes uniformly; reconstruct per-coordinate mean of survivors
  (missing coordinate -> 0). Self-knowing reconstruction subtracts b;
  unaware does not. PASS iff holographic+self-knowing RMSE <= 0.20 at
  both 50% and 75% destruction, fragment+self-knowing RMSE >= 0.35
  at 75%, and holographic+unaware RMSE >= 0.35 at 75% (self-knowing
  necessary, holography necessary).
- **F5 Interplanetary delay needs context/predictor.** Scalar delayed
  healing feedback, delay d=12, gain k=0.20 (> kc(12)=0.125, plain
  unstable by v0.2.0 cycle law), x0=1, noise sigma=0.01, 400 steps.
  Plain: kick uses delayed measurement x_{t-d}. Context/predictor:
  controller stores its own kick history (context set) and predicts
  current state x_hat = x_{t-d} - k*sum of kicks since, kick uses
  x_hat. PASS iff plain late RMS (steps 200-400) >= 0.30 (does not
  converge) and predictor late RMS <= 0.10 (converges), ratio <= 0.35.
- **F6 Self-knowing fraction convergence threshold.** N=256, fraction q
  self-knowing (healthy reference carriers, initially crystallized),
  others adopt when crystallized fraction exceeds theta_i ~ U(0.2,0.6)
  (same cascade as F2, q = seed fraction, interpreted as self-knowing
  fraction). Sweep q in 0.00..0.60 step 0.02. PASS iff there is a
  threshold q* in [0.05,0.55] such that final crystallized fraction
  <= 0.30 at q*-0.10 (or q=0 if q*<0.10) and >= 0.80 at q*+0.10,
  and final fraction is monotone nondecreasing in q (median curve,
  allowing <=0.02 dips).

Thresholds frozen. FAILs kept. Sweeps (observer accuracy, destruction
curve, delay d, threshold distribution) exploratory after claims,
clearly labelled.
