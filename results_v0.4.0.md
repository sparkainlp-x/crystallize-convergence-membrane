<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

<!--
EXTRACTION NOTE (crystallize-convergence-membrane): the results below is
reproduced verbatim from civilization-membrane v0.4.0 (main eb19edfd),
where claims F1-F6 were frozen before measuring and measured. It was
NOT newly preregistered for this standalone extraction.
-->


# Results v0.4.0 — synergy, crystallize, holographic recreation

Prereg frozen before measuring (`prereg_v0.4.0.md`). Primary seeds
901-964, robustness 1001-1064 agree on every verdict. **6/6 PASS.**

Classical toy only. Metaphor. No claim about real planets, history,
trauma/healing in people, consciousness, infinity, or simulation
proof. "Holographic" = each node stores noisy whole-pattern copy.
"Crystallize" = abrupt lock transition in the toy.

| Claim | Verdict | Numbers (primary) |
|---|---|---|
| F1 synergy superadditive | PASS | log-effects: observer 0.000, calibrator 0.454, healer 1.012, sum 1.466; triad **3.546** (> sum+0.25, >=2) |
| F2 crystallize threshold | PASS | final crystallized 0.199 at seed q0=0.20 -> **1.000 at q0=0.22**; width 0.02 <= 0.15 |
| F3 role ordering | PASS | median err baseline 1.002, observer 1.002 (nothing), calibrator 0.636 (partial), healer 0.364 (partial), triad **0.029** (full) |
| F4 holographic recreation | PASS | RMSE holo+knowing 0.060 (50% destroyed), **0.090 (75%)**; fragment+knowing 0.700, holo+unaware 0.507 at 75% |
| F5 interplanetary delay | PASS | d=12,k=0.20 late RMS plain huge (unstable, no saturation in toy), predictor/context **0.037** |
| F6 self-knowing threshold | PASS | q* found 0.12 by frozen rule; curve monotone, jump 0.199 (q=0.20) -> 1.000 (q=0.22) |

Pairs (exploratory context, same run): cal+heal err 0.160,
obs+heal 0.364 (= healer alone; observer without calibrator adds
nothing), obs+cal 0.558. The triad is not any pair: observer needs
calibrator to act on what it sees; calibrator needs observer to
reweight targeted instead of heuristic; healer needs consensus
cleaned before actuating.

Exploratory delay sweep: d=4 plain RMS 0.026 (stable, predictor
unneeded), d=8 plain 7.08 vs predictor 0.032, d=20 plain unstable
vs predictor 0.042. Predictor value appears only past kc(d).

Honest caveats: observer-alone effect is exactly 0 by construction
(no actuation channel) — F3 tests the architecture definition, not
nature. Plain delayed feedback diverges exponentially (no saturation
term), so its RMS magnitude is not meaningful, only non-convergence.
Cascade threshold location is set by theta~U(0.2,0.6) minimum; the
sharpness (width 0.02) is the measured content. Superadditivity here
is in log-error at fixed horizon for this complementary-role
architecture; it does not overturn the generational superadditivity
FAIL in its own model.

Convergence reading (toy): self-knowing carriers above ~22% seed
fraction crystallize the whole membrane; below, they remain isolated
islands. Holographic self-knowing pattern survives 75% destruction.
Interplanetary links converge only with stored context (predictor).
