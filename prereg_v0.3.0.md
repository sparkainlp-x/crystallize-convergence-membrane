<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.3.0 — corrected external-agent laws (frozen before measuring)

Recalibration of v0.2.0 (1/7 PASS). **G1/G2/G4/G5/G6/G7 stay FAIL
forever; no v0.2.0 threshold is moved.** New claims are the corrected
laws found by v0.2.0 exploratory + post-hoc fresh-seed work, frozen
here before measuring on new fresh seeds. Primary seeds 2101-2164,
robustness 2201-2264. Medians unless stated. Substrate as v0.2.0:
N=256 spatial torus + shortcuts, q0=0.10 unless stated, calibrate
theta-0.25, entrenchment +0.003/step (stated assumption), batch
4/step continuous unless stated. Classical toy, metaphor, non-claims
as README.

- K1 Mode x strategy law: converting blockers ignites, calibrating
  them does nothing, concentrating fails in both modes.
  convert/highest-theta B=16 final >= 0.80 AND
  calibrate/highest-theta B=16 final <= 0.30 AND
  convert/frontier B=16 final <= 0.40 AND
  convert/random B=16 final >= 0.80.
- K2 Nucleation dose law: entropy-guided calibrate has a dose
  threshold: B=8 final <= 0.40, B=20 final >= 0.80, and
  entropy B=20 exceeds adaptive B=20 by >= 0.30. Minimal effective
  calibrate dose is ~8% of nodes with nucleation targeting, not
  frontier targeting at any tested dose <= 20.
- K3 Timing law at threshold dose: entropy calibrate B=24:
  pulse final >= 0.80, delayed (t>=15) final <= 0.40, periodic
  (every 5 steps) final <= 0.40. Timing matters near dose
  threshold (contrast G4 FAIL at sub-threshold B=16).
- K4 Adversarial threshold law: adversarial B=16 suppresses only
  near threshold: q0=0.16 no-external final >= 0.80 and adversarial
  final <= 0.40; q0=0.22 adversarial final >= 0.80 (immune above
  threshold, the G6 FAIL restated as law).
- K5 Coordination-at-scale law: multi-agent coordinated B=32 final
  >= 0.80, uncoordinated B=32 final <= 0.40, difference >= 0.50.
  (G5 FAIL was at B=16; coordination value grows with dose because
  duplicate targeting wastes a growing share.)
- K6 Observer-nothing + nucleation-vs-frontier: observe B=32 final
  within 0.02 of no-external baseline, AND entropy calibrate B=32
  final >= 0.80, AND frontier calibrate B=32 final <= 0.50.

FAILs kept. No threshold moving after measuring.
