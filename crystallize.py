# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Crystallize convergence membrane: triad synergy / crystallize
threshold / holographic recreation / interplanetary delay toy.

Extracted standalone from civilization-membrane v0.4.0
(main eb19edfd), where claims F1-F6 were preregistered (frozen
before measuring) and measured 6/6 PASS. The v0.4.0 model code
below is reused verbatim from civilization.py (plus N=128), so
re-running reproduces the original numbers exactly. This is an
extraction, not a new preregistration.

Classical simulation only. Metaphor. No claim about real planets,
real history, real trauma/healing in people, consciousness,
infinity, or proof that reality is a simulation (unfalsifiable
here). "Holographic" = each node stores a noisy copy of the whole
pattern vector. "Crystallize" = abrupt lock transition in the toy.
"""
import numpy as np

N = 128


# --- v0.4.0 synergy / crystallize / holographic (prereg_v0.4.0.md frozen) ---

def _role_ablation(rng, observer, calibrator, healer, steps=60,
                   sigma=0.03):
    """Triad ablation. Channels bias (0,0,1); consensus c = w.readings.
    Observer identifies healthy channels (no actuation). Calibrator
    reweights (targeted with observer, disagreement heuristic alone)
    + weak actuation. Healer actuates toward consensus alpha=0.05."""
    x = rng.normal(1.0, 0.25, N)
    w = np.full((N, 3), 1.0 / 3.0)
    bias = np.array([0.0, 0.0, 1.0])
    healthy = np.array([0.5, 0.5, 0.0])
    for _ in range(steps):
        readings = bias[None, :] + rng.normal(0, sigma, (N, 3))
        c = np.sum(w * readings, axis=1)
        if calibrator:
            if observer:
                w = w + 0.20 * (healthy[None, :] - w)
            else:
                disagree = np.abs(readings - c[:, None])
                w = w * np.exp(-0.05 * disagree)
                w = w / w.sum(axis=1, keepdims=True)
            x = x - 0.01 * (x - c)
        if healer:
            x = x - 0.05 * (x - c)
        x = x + rng.normal(0, 0.001, N)
    return float(np.median(np.abs(x)))


def f1_f3_roles(seeds):
    conds = {
        "baseline": (False, False, False),
        "observer": (True, False, False),
        "calibrator": (False, True, False),
        "healer": (False, False, True),
        "triad": (True, True, True),
        "cal_heal": (False, True, True),
        "obs_heal": (True, False, True),
        "obs_cal": (True, True, False),
    }
    out = {}
    for name, (o, cal, h) in conds.items():
        errs = [_role_ablation(np.random.default_rng(s), o, cal, h)
                for s in seeds]
        out[name] = float(np.median(errs))
    return out


def _cascade(rng, q0, n=256):
    """Threshold cascade: crystallize when global fraction > theta_i."""
    theta = rng.uniform(0.2, 0.6, n)
    cryst = np.zeros(n, bool)
    k = int(round(q0 * n))
    if k:
        cryst[rng.choice(n, k, replace=False)] = True
    for _ in range(100):
        frac = cryst.mean()
        new = cryst | (theta < frac)
        if new.sum() == cryst.sum():
            break
        cryst = new
    return float(cryst.mean())


def f2_f6_cascade(seeds):
    qs = np.round(np.arange(0.0, 0.601, 0.02), 2)
    curve = {}
    for q in qs:
        finals = [_cascade(np.random.default_rng(s), float(q))
                  for s in seeds]
        curve[float(q)] = float(np.median(finals))
    return curve


def f4_holographic(seeds):
    M, n_nodes, b, sigma = 32, 128, 0.5, 0.5
    out = {}
    for destroy in (0.50, 0.75):
        for mode in ("holo_knowing", "holo_unaware", "fragment_knowing"):
            rmses = []
            for s in seeds:
                rng = np.random.default_rng(s)
                p = rng.normal(0, 1, M)
                keep = rng.random(n_nodes) >= destroy
                if mode.startswith("holo"):
                    stored = p[None, :] + b + rng.normal(
                        0, sigma, (n_nodes, M))
                    recon = stored[keep].mean(axis=0) if keep.any() \
                        else np.zeros(M)
                else:
                    recon = np.zeros(M)
                    for j in range(M):
                        nodes = [i for i in range(n_nodes)
                                 if i % M == j and keep[i]]
                        if nodes:
                            vals = p[j] + b + rng.normal(
                                0, sigma, len(nodes))
                            recon[j] = vals.mean()
                if mode.endswith("knowing"):
                    recon = recon - b
                rmses.append(np.sqrt(np.mean((recon - p) ** 2)))
            out[(destroy, mode)] = float(np.median(rmses))
    return out


def _delayed_predictor(rng, predictor, d=12, k=0.20, steps=400,
                       sigma=0.01):
    hist = [1.0] * (d + 1)      # x history, hist[-1] current-ish
    kicks = []                   # kick u_t applied each step
    x = 1.0
    series = []
    for t in range(steps):
        delayed = hist[0]
        if predictor:
            # x_hat = delayed - k * sum of kicks applied since delayed
            recent = kicks[-d:] if d else []
            x_hat = delayed - k * float(np.sum(recent))
            u = x_hat
        else:
            u = delayed
        kicks.append(u)
        x = x - k * u + rng.normal(0, sigma)
        hist.append(x); hist.pop(0)
        series.append(x)
    series = np.array(series)
    return float(np.sqrt(np.mean(series[200:400] ** 2)))


def f5_interplanetary(seeds, d=12):
    out = {}
    for name, pred in (("plain", False), ("predictor", True)):
        rms = [_delayed_predictor(np.random.default_rng(s), pred, d=d)
               for s in seeds]
        out[name] = float(np.median(rms))
    return out
