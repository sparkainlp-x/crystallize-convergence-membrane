<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.2.0 — external-agent calibration execution
# for higher crystallize events (frozen before measuring)

Classical toy simulation only. Metaphor. **No claim about real
planets, real history, real trauma/healing in people, consciousness,
infinity, or proof that reality is a simulation.** "External agent"
means only: an outside controller that can observe node attributes
and spend a limited intervention budget on nodes in the toy.
"Crystallize" means only: an abrupt lock transition in the toy.
No threshold from v0.4.0 (F1–F6, extraction provenance) is moved;
earlier FAILs stay FAIL. This package's own version line starts at
v0.2.0 for the external-agent study; the v0.4.0 files are the
civilization-membrane extraction reproduced for provenance.

Fresh seeds: primary 1101–1164, robustness 1201–1264 (64 paired
each). Medians across seeds unless stated.

## Model (new spatial substrate, stated in full)

- N = 256 nodes on a 16×16 torus, Moore (8-neighbour) adjacency,
  plus 96 seeded random shortcut edges (degree heterogeneity, so
  "hub" is defined). Quadrants split at row/col 8; **border** nodes
  are rows/cols 7–8 (quadrant boundary).
- Adoption thresholds theta_i ~ U(0.2, 0.6) (same distribution as
  v0.4.0 cascade, so the ~22% global threshold is the reference).
  Node error attribute e_i = 0.7·theta_i + 0.3·u_i, u_i ~ U(0,1).
- Initial crystallized (self-knowing) seed fraction q0, random nodes,
  absorbing. Dynamics per step: uncrystallized node crystallizes iff
  exposure E_i = 0.35·(global crystallized fraction)
  + 0.65·(crystallized neighbour fraction) exceeds theta_i.
- **Entrenchment:** theta_i rises +0.003/step while uncrystallized
  (cap 0.95) — delay is costly by construction; this is a stated
  model assumption, and timing claims test its consequences, not
  nature.
- Horizon 60 steps. Metrics: final crystallized fraction, time to
  ≥80% crystallized (speed), dose efficiency (final gain over
  no-external baseline per intervention), minimal dose reaching
  ≥80% median final, effective threshold q* (smallest swept q0 with
  median final ≥80%).

## External agent: actions, strategies, timing

Budget B interventions. Action modes:
- **calibrate**: theta_i −= 0.25 (floor 0.02), permanent.
- **convert** (healer): crystallize node directly.
- **observe**: no actuation (control).
- **adversarial**: theta_i += 0.25 on targeted crystallized-adjacent
  / seed-frontier nodes (resistance injection).

Targeting strategies (selection re-evaluated each batch; already
treated / crystallized nodes excluded except adversarial):
random; highest-error (max e_i); lowest-theta; highest-theta;
border-first (border nodes, frontier tie-break); hub (max degree);
disagreement-guided (max min(crystallized, uncrystallized)
neighbours); entropy-guided (max local binary entropy of neighbour
states × uncrystallized neighbours); frontier (max crystallized
neighbours, low-theta tie-break); adaptive-threshold (frontier node
whose theta − E_i gap is smallest positive — minimal push);
multi-agent coordinated (4 agents, one per quadrant, frontier
targeting inside own quadrant, no overlap); multi-agent
uncoordinated (4 agents all target global frontier independently,
duplicate picks waste budget).

Timing executions: pulse (all B at t=0), continuous (batch 4/step),
periodic pulse (batch 4 every 5 steps), delayed (continuous starting
t=15). Main strategy comparison: calibrate mode, continuous,
q0 = 0.10 (below the 22% reference), B = 16 (6.25% of nodes).

## Claims (frozen)

- **G1 Threshold lowering.** q0 = 0.10, B = 16 calibrate continuous:
  adaptive-threshold median final ≥ 0.80 while no-external median
  final ≤ 0.30; and effective q* at B = 16 (adaptive) is at least
  0.08 below no-external q* over q0 sweep {0.02,…,0.30 step 0.02}.
- **G2 Targeting beats random.** Same setting: adaptive-threshold
  final ≥ random final + 0.30, and frontier final ≥ random + 0.15.
  (Hub/border/disagreement/entropy/error strategies are swept and
  reported; no claim frozen for each — honest ranking, not assumed.)
- **G3 Action-mode ordering.** q0 = 0.10, B = 16, adaptive targeting
  where applicable: convert final ≥ calibrate final ≥ observe
  final, and observe final equals no-external final within 0.02
  (observer alone does nothing, as in F3).
- **G4 Timing.** q0 = 0.10, B = 16 calibrate adaptive: delayed
  (t = 15) final ≤ continuous final − 0.15 (entrenchment makes
  delay costly); continuous final ≥ pulse final − 0.05
  (re-targeting does not hurt vs one pulse).
- **G5 Multi-agent coordination.** q0 = 0.10, B = 16 calibrate
  continuous: coordinated final ≥ uncoordinated final + 0.10.
- **G6 Adversarial suppression.** q0 = 0.22 (at reference threshold),
  B = 16 adversarial continuous, frontier targeting: final ≤
  no-external final − 0.30.
- **G7 Minimal dose / dose efficiency.** q0 = 0.10, calibrate
  continuous, B sweep {0,4,8,12,16,24,32,48}: adaptive-threshold
  reaches median final ≥ 0.80 at some B ≤ 16; random does not reach
  ≥ 0.80 at B = 16 (minimal-dose advantage ≥ 2× if random reaches
  at 32, reported either way).

Thresholds frozen. FAILs kept. Full strategy × dose × q0 sweeps,
timing variants, and mode variants beyond the claims are
exploratory, clearly labelled.
