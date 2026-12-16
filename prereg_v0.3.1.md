<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.3.1 — dose law corrected statistic (frozen before measuring)

Recalibration of v0.3.0 K2 FAIL (entropy B=20 median 0.293 primary
vs 1.000 robustness). **K2 stays FAIL; no threshold moved.** The
failure mode is statistical: at threshold dose outcomes are bimodal,
so median is seed-sensitive. Corrected claims use reach-fraction
(fraction of seeds final >= 0.80) and mean, frozen before measuring
on fresh seeds. Primary 2301-2364, robustness 2401-2464. Substrate
as v0.2.0/v0.3.0, q0=0.10, entropy-guided calibrate, continuous
unless stated.

- L1 Bimodality at threshold dose: entropy B=20 finals are bimodal:
  reach80 fraction in [0.25, 0.75] AND fraction final <= 0.40
  >= 0.25. (Explains K2 median flip; neither mode is negligible.)
- L2 Dose law in reach terms: reach80(B=8) <= 0.10,
  reach80(B=24) >= 0.55, and reach80 is non-decreasing over
  B = 8, 16, 20, 24, 32.
- L3 Mean dose law: mean final B=24 >= 0.65 and mean B=24 exceeds
  adaptive B=24 mean by >= 0.30. (Mean, unlike median, is stable
  across the bimodal threshold.)
- L4 Pulse reach law: entropy B=24 pulse reach80 >= continuous
  reach80, and pulse reach80 >= 0.65. (Timing law K3 in reach
  terms; early concentration raises ignition probability.)

FAILs kept. No threshold moving after measuring.
