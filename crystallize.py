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


# --- v0.2.0 external-agent calibration (prereg_v0.2.0.md frozen) ---
# Spatial substrate: 16x16 torus, Moore adjacency + random shortcuts.
# External agent spends budget B: calibrate (theta-=0.25), convert
# (crystallize), observe (nothing), adversarial (theta+=0.25).
# Entrenchment: theta += 0.003/step while uncrystallized (stated
# model assumption; delay costly by construction).

GRID = 16
NN = GRID * GRID


def _build_graph(rng, n_shortcuts=96):
    """Edge list (src, dst) undirected, deduplicated, no self loops."""
    edges = set()
    for r in range(GRID):
        for c in range(GRID):
            i = r * GRID + c
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    j = ((r + dr) % GRID) * GRID + ((c + dc) % GRID)
                    edges.add((min(i, j), max(i, j)))
    added = 0
    while added < n_shortcuts:
        i, j = rng.integers(0, NN, 2)
        if i == j:
            continue
        e = (min(int(i), int(j)), max(int(i), int(j)))
        if e in edges:
            continue
        edges.add(e)
        added += 1
    src = np.array([e[0] for e in edges])
    dst = np.array([e[1] for e in edges])
    # directed both ways for neighbour aggregation
    return (np.concatenate([src, dst]), np.concatenate([dst, src]))


def _quadrant(idx):
    r, c = divmod(int(idx), GRID)
    return (r >= 8) * 2 + (c >= 8)


_BORDER = np.array([(r in (7, 8) or c in (7, 8))
                    for r in range(GRID) for c in range(GRID)])
_QUAD = np.array([_quadrant(i) for i in range(NN)])


def _select(strategy, k, cryst, theta, err, degree, treated,
            src, dst, rng, exposure, local_frac):
    """Pick up to k node indices to treat under `strategy`."""
    cand = np.where(~cryst & ~treated)[0]
    if k <= 0 or len(cand) == 0:
        return np.array([], dtype=int)
    if strategy == "random":
        return rng.choice(cand, size=min(k, len(cand)), replace=False)
    if strategy in ("multi_coord", "multi_uncoord"):
        picks = []
        per = max(1, k // 4)
        for agent in range(4):
            if strategy == "multi_coord":
                pool = cand[_QUAD[cand] == agent]
            else:
                pool = cand  # all agents see global frontier: duplicates
            if len(pool) == 0:
                continue
            score = local_frac[pool] * 10 - theta[pool]
            order = pool[np.argsort(-score)]
            picks.extend(order[:per].tolist())
        if strategy == "multi_coord":
            picks = list(dict.fromkeys(picks))[:k]
        # uncoordinated: duplicates kept in list; caller wastes budget
        return np.array(picks[:k], dtype=int)
    cn = local_frac * degree          # crystallized neighbour count
    un = degree - cn
    if strategy == "highest_error":
        score = err
    elif strategy == "lowest_theta":
        score = -theta
    elif strategy == "highest_theta":
        score = theta
    elif strategy == "border":
        score = _BORDER.astype(float) * 10 + local_frac - 0.1 * theta
    elif strategy == "hub":
        score = degree.astype(float) + 0.01 * local_frac
    elif strategy == "disagreement":
        score = np.minimum(cn, un) + 0.01 * local_frac
    elif strategy == "entropy":
        p = np.clip(local_frac, 1e-9, 1 - 1e-9)
        h = -(p * np.log(p) + (1 - p) * np.log(1 - p))
        score = h * np.maximum(un, 0)
    elif strategy == "frontier":
        score = cn * 10 - theta
    elif strategy in ("entropy_hub", "nucleation"):
        # POST-HOC exploratory (derived from v0.2.0 ranking; validated
        # on fresh seeds in run_v020_exploratory.py, not preregistered)
        p_ = np.clip(local_frac, 1e-9, 1 - 1e-9)
        h = -(p_ * np.log(p_) + (1 - p_) * np.log(1 - p_))
        if strategy == "entropy_hub":
            score = h * np.maximum(un, 0) + 0.15 * degree - theta
        else:  # nucleation: low-theta nodes away from existing front
            score = -theta - 0.5 * cn + 0.05 * degree
    elif strategy == "adaptive":
        gap = theta - exposure
        # frontier nodes with smallest positive gap first; then any
        # smallest positive gap; already-converting nodes last
        score = np.where(
            gap > 0,
            (cn > 0) * 100 - gap,
            -100 + gap)
    else:
        raise ValueError(strategy)
    order = cand[np.argsort(-score[cand])]
    return order[:k]


def external_run(seed, q0=0.10, budget=16, strategy="adaptive",
                 mode="calibrate", timing="continuous", steps=60,
                 batch=4):
    """One external-agent crystallize run. Returns dict of metrics."""
    rng = np.random.default_rng(seed)
    src, dst = _build_graph(rng)
    degree = np.bincount(src, minlength=NN).astype(float)
    theta = rng.uniform(0.2, 0.6, NN)
    err = 0.7 * theta + 0.3 * rng.random(NN)
    cryst = np.zeros(NN, bool)
    k_seed = int(round(q0 * NN))
    if k_seed:
        cryst[rng.choice(NN, k_seed, replace=False)] = True
    treated = np.zeros(NN, bool)
    spent = 0
    t80 = None

    def batch_at(t):
        if spent >= budget or mode == "observe" or budget == 0:
            return 0
        if timing == "pulse":
            return budget if t == 0 else 0
        if timing == "delayed":
            return batch if t >= 15 else 0
        if timing == "periodic":
            return batch if t % 5 == 0 else 0
        return batch  # continuous

    for t in range(steps):
        want = min(batch_at(t), budget - spent)
        if want > 0:
            cn = np.bincount(src, weights=cryst[dst].astype(float),
                             minlength=NN)
            local_frac = cn / degree
            exposure = 0.35 * cryst.mean() + 0.65 * local_frac
            if mode == "adversarial":
                # target frontier uncrystallized + seed-adjacent nodes
                picks = _select("frontier", want, cryst, theta, err,
                                degree, treated, src, dst, rng,
                                exposure, local_frac)
            else:
                picks = _select(strategy, want, cryst, theta, err,
                                degree, treated, src, dst, rng,
                                exposure, local_frac)
            for i in picks:
                spent += 1
                if treated[i] or cryst[i]:
                    continue  # duplicate / wasted budget (uncoord)
                treated[i] = True
                if mode == "calibrate":
                    theta[i] = max(0.02, theta[i] - 0.25)
                elif mode == "convert":
                    cryst[i] = True
                elif mode == "adversarial":
                    theta[i] = min(0.95, theta[i] + 0.25)
        # dynamics step
        cn = np.bincount(src, weights=cryst[dst].astype(float),
                         minlength=NN)
        exposure = 0.35 * cryst.mean() + 0.65 * (cn / degree)
        new = (~cryst) & (exposure > theta)
        cryst = cryst | new
        theta = np.where(cryst, theta, np.minimum(0.95, theta + 0.003))
        if t80 is None and cryst.mean() >= 0.80:
            t80 = t + 1
    return {"final": float(cryst.mean()), "t80": t80,
            "spent": int(spent)}


STRATEGIES = ["random", "highest_error", "lowest_theta",
              "highest_theta", "border", "hub", "disagreement",
              "entropy", "frontier", "adaptive",
              "multi_coord", "multi_uncoord"]


def external_median(seeds, **kw):
    runs = [external_run(s, **kw) for s in seeds]
    finals = [r["final"] for r in runs]
    t80s = [r["t80"] for r in runs if r["t80"] is not None]
    return {
        "final_median": float(np.median(finals)),
        "final_mean": float(np.mean(finals)),
        "frac_reach80": float(np.mean([f >= 0.80 for f in finals])),
        "t80_median_reachers": (float(np.median(t80s))
                                if t80s else None),
    }
