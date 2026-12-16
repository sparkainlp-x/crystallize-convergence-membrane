<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.5.0 — reward mechanisms for external / super agents

Prereg `prereg_v0.5.0.md` frozen before measuring. Primary seeds
3101-3164, robustness 3201-3264; verdicts agree on every claim.
**6/8 PASS. FAILs kept, no threshold moved.** Classical toy only,
metaphor; greedy proxy-reward maximisation, not learned RL, no claim
about real AI alignment, people, or organizations.

## Conditions (mean final / median / reach80 / proxy_rate)

Primary (robustness in parentheses where it differs materially):

| Condition | Mean | Median | Reach80 | Proxy |
|---|---|---|---|---|
| conformity | 0.283 | 0.242 | 0.047 | 0.976 |
| hacking_immediate | 0.214 | 0.207 | 0.000 | 1.000 |
| intrinsic_entropy | 0.802 | 1.000 | 0.734 | 0.747 |
| diversity | 0.672 (0.846) | 1.000 | 0.562 (0.797) | 0.827 |
| nucleation_shaped | 0.658 | 1.000 | 0.562 | 0.692 |
| extrinsic_global | 0.705 | 1.000 | 0.625 | 0.600 |
| delayed_diversity (stale 10) | 0.672 | 1.000 | 0.562 | 0.827 |
| shared_team B=32 | 0.934 | 1.000 | 0.906 | 0.825 |
| individual B=32 | 0.145 | 0.139 | 0.000 | 0.641 |
| super_concentrated (strength 0.50) | 0.276 | 0.242 | 0.031 | 1.000 |
| weak_scattered (strength 0.25) | 0.672 | 1.000 | 0.562 | 0.827 |
| super_global_blocker convert B=12 | 0.641 | 1.000 | 0.547 | 1.000 |
| weak_random_convert B=12 | 0.477 | 0.252 | 0.312 | 1.000 |

Diversity incentive dose reach80: B=8 0.000, B=16 0.141,
B=24 0.562, B=32 0.891 (robustness 0.016/0.234/0.797/0.922).

## Claims

- **R1 PASS** diversity beats conformity by +0.389 mean.
- **R2 PASS** hacking divergence: proxy_rate 1.000 (perfect) yet
  final mean 0.214, reach80 0.000 — the agent maximises immediate
  treated-node crystallisation and crystallizes nothing. Conformity
  proxy 0.976, final 0.283. **Proxy success anti-correlates with
  true crystallize across designs.**
- **R3 PASS** intrinsic entropy 0.802 beats extrinsic-immediate
  hacking 0.214 by +0.588. Curiosity about mixed neighbourhoods
  beats payoff for immediate wins.
- **R4 FAIL kept** delayed diversity identical to diversity
  (0.672 = 0.672). Design flaw disclosed: B=24 at batch=4 is spent
  in 6 steps, so a 10-step stale state never binds. The claim as
  frozen is untested, not confirmed.
- **R5 PASS** shared team 0.934 vs individual 0.145 (+0.789).
  Same score function; territories + shared treated-set vs duplicate
  waste. Reward sharing is the largest single effect measured.
- **R6 PASS** many weak scattered (strength 0.25) 0.672 vs one
  super concentrated (strength 0.50) 0.276 (+0.396). Double
  capability concentrated on conformity loses to weak diversity.
- **R7 PASS** incentive dose monotone, reach80 0.000 -> 0.891.
- **R8 FAIL kept** nucleation shaping 0.658 is not within 0.05 of
  intrinsic entropy 0.802 (gap 0.144), though it beats conformity
  by +0.375. Potential shaping alone is good, not near-best.

## Exploratory (post-hoc, fresh seeds 3301-3364, no verdicts)

- Corrected delay: batch=1 spreading B=24 over 24 steps kills all
  conditions (mean ~0.20, reach80 0) — slow execution/entrenchment
  dominates delay. At batch=4, stale state delay 2/3/5 *helps*
  diversity (mean 0.689 -> 0.760/0.782/0.760): ignoring the current
  front forces scattered nucleation. Delayed reward is not simply
  harmful here; stale-front blindness can be a feature.
- Hybrid reward (intrinsic + 2*diversity + 2*nucleation): mean
  0.889, reach80 0.844 vs intrinsic 0.748/0.656, diversity
  0.689/0.578 on fresh seeds. Best design found, post-hoc.
- Super global blocker convert B=12 (0.641) beats weak random
  convert B=12 (0.477): a super agent wins when its capability is
  global targeting of blockers with convert mode, not concentration.

## Best reward design (toy)

**Shared team reward + hybrid intrinsic/diversity/nucleation score,
scattered territories, dose B>=24-32, early execution.** Never reward
immediate treated-node success or conformity: proxy 1.000, world
unchanged. Reward mixed-neighbourhood curiosity, independence from
already-treated nodes, and low-threshold nucleation potential; share
the reward and the treated-set across agents so duplicates cannot
eat the budget. Super-agent capability helps only as global
blocker targeting (convert), not as concentrated strength.

Run: `python3 run_v050.py` writes `results_v0.5.0.json`.
Tests: `test_crystallize_v050.py` (3 passed).
