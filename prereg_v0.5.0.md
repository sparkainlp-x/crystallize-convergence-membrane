<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.5.0 — reward mechanisms for external / super agents

Frozen BEFORE measuring v0.5.0. No threshold moved after seeing
results. FAILs kept. Classical toy only, metaphor; no claim about
real AI alignment, people, organizations, or incentives in nature.
"Reward" here = a proxy score a greedy external agent maximises when
choosing which nodes to treat. It is not learned RL and not qualia.

## Substrate (unchanged from v0.2.0-v0.3.1)

16x16 torus + 96 shortcuts, N=256, theta~U(0.2,0.6), q0=0.10
sub-threshold seeds, exposure=0.35*global+0.65*local, entrenchment
theta+=0.003/step uncrystallized, steps=60, continuous batch=4.
Default mode calibrate (theta-=0.25), default budget B=24.
Primary seeds 3101-3164, robustness 3201-3264. Verdicts on primary;
robustness reported.

## Reward designs (greedy proxy maximisation)

- conformity: score by crystallized-neighbour fraction (treat where
  agreement already high).
- hacking_immediate: score by smallest |theta-exposure| gap
  (treated node most likely to crystallize next step = proxy hit).
- intrinsic_entropy: local binary entropy x uncrystallized neighbours
  (curiosity, no extrinsic payoff signal).
- diversity: entropy - crystallized neighbours + toroidal distance
  to already-treated nodes (independence / novelty reward).
- nucleation_shaped: potential-based shaping, low theta away from
  front + degree (known v0.2.0 exploratory strategy, now as reward).
- extrinsic_global: degree x uncrystallized fraction - theta
  (expected downstream spread payoff).
- delayed_diversity: diversity score computed on state 10 steps stale
  (delayed reward / stale credit assignment).
- shared_team: 4 agents, quadrant territories, diversity score,
  shared treated-set (team reward).
- individual: 4 agents, same diversity score, no territories and no
  shared treated-set, duplicate picks waste budget (individual reward).
- super_concentrated: 1 high-capability agent, calibrate strength
  0.50 (double), conformity/frontier concentration, B=24.
- weak_scattered: many weak agents, calibrate strength 0.25,
  diversity scattered, B=24 (equal intervention count).
- super_global_blocker (exploratory): convert highest-theta, B=12.
- weak_random_convert (exploratory): convert random, B=12.

Proxy metric: proxy_rate = fraction of spent interventions whose
treated node is crystallized within 2 steps after treatment.

## Frozen claims

- R1 Diversity/independence reward beats conformity reward:
  mean final diversity >= conformity + 0.20 (B=24 calibrate).
- R2 Reward hacking divergence: hacking_immediate mean final
  <= conformity + 0.05 AND its proxy_rate > diversity proxy_rate.
  (High proxy, low true crystallize.)
- R3 Intrinsic beats extrinsic-immediate: intrinsic_entropy mean
  final >= hacking_immediate + 0.20.
- R4 Delayed reward hurts: delayed_diversity mean final
  <= diversity - 0.10.
- R5 Reward sharing beats individual reward: shared_team mean final
  >= individual + 0.20 (B=32 calibrate, isolating sharing:
  same diversity score, territories+shared treated-set vs duplicates).
- R6 Many weak scattered beat one super concentrated:
  weak_scattered mean final >= super_concentrated + 0.30,
  despite super calibrate strength 0.50 vs weak 0.25, equal B=24.
- R7 Incentive dose law: diversity reach80 monotone non-decreasing
  over B=8,16,24,32 and reach80(B=32) >= reach80(B=8) + 0.50.
- R8 Nucleation reward shaping is near-best: nucleation_shaped mean
  final >= intrinsic_entropy - 0.05 AND >= conformity + 0.20.

Exploratory (no verdict): extrinsic_global, super_global_blocker vs
weak_random_convert at B=12, all proxy_rates, t80, dose means.
