"""Experiment 004: ISP sweeps on the v0 model. Run: python -m brain_executor.isp_experiment SWEEP [seeds]

Results are written to output/isp_<sweep>.json (git-ignored), one seed per process job.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

from . import atlas
from .measures import summarize
from .model import normalize_rows, simulate
from .params import load_isp, load_scenario
from .run import FS, METRICS, _parallel

EXTRA = ("mean_rate", "mean_c4", "rate_last10", "c4_last10", "c4_drift_pct", "settle_s", "clip_frac")
COLUMNS = METRICS + EXTRA
OFF = 1e12  # tau so large that C4 does not move: diagnostics without changing the model
GRIDS = {
    "alpha": np.round(np.arange(0, 1.01, 0.1), 2),
    "rho": np.arange(1.0, 4.01, 0.5),
    "tau": np.array([0.1, 0.5, 2.0, 10.0, 50.0]),
}


def isp_dict(pyr="full", **override):
    p = {k: v.value for k, v in load_isp().items()}
    d = dict(rho=p["rho"], tau=p["tau"], bound=p["isp_bound"], c4_min=p["c4_min"], pyr=pyr)
    return d | override


def _diagnostics(info, discard, i):
    """Convergence of mean C4 over regions (run i), from t = 0, recorded at FS."""
    c4, rate = info["c4_trace"][:, i], info["rate_trace"][:, i]
    k, w = int(discard * FS), 10 * FS
    final = c4[-w:].mean()
    drift = 100 * (c4[-w:].mean() - c4[-2 * w:-w].mean()) / final
    outside = np.nonzero(np.abs(c4 - final) > 0.05 * abs(final))[0]
    settle = (outside[-1] + 1) / FS if len(outside) else 0.0
    return [rate[k:].mean(), c4[k:].mean(), rate[-w:].mean(), final, drift, settle, info["clips"][i] / info["steps"]]


def _job(job):
    sweep, mode, seed, duration, discard = job
    grid = GRIDS[sweep]
    v = load_scenario("typical").values()
    rows = []
    if sweep == "alpha":
        v = v | {"beta": 0.25, "alpha": grid[:, None]}
        isp = None if mode == "off" else isp_dict(pyr=mode if mode == "local" else "full")
    elif sweep == "rho":
        v = v | {"alpha": 0.5, "beta": 0.25}
        isp = isp_dict(rho=grid[:, None]) if mode != "off" else isp_dict(tau=OFF)
        if mode == "off":
            grid = grid[:1]
    else:
        v = v | {"alpha": 0.5, "beta": 0.25}
        isp = isp_dict(tau=grid[:, None])
    info = {}
    out = simulate(v, normalize_rows(atlas.connectome()), duration, discard, seed, fs=FS, isp=isp, info=info)
    for i in range(out.shape[1]):
        s = summarize(out[:, i], FS)
        rows.append([s[m] for m in METRICS] + (_diagnostics(info, discard, i) if info else [np.nan] * len(EXTRA)))
    return np.array(rows)


def run(sweep, modes, seeds=3, duration=60, discard=10):
    jobs = [(sweep, m, s, duration, discard) for m in modes for s in range(seeds)]
    t = time.time()
    res = _parallel(_job, jobs)
    print(f"{sweep}: {len(jobs)} jobs in {time.time() - t:.0f} s", flush=True)
    return {m: np.stack(res[i * seeds:(i + 1) * seeds]) for i, m in enumerate(modes)}


MODES = {"alpha": ("off", "on", "local"), "rho": ("on", "off"), "tau": ("on",)}

if __name__ == "__main__":
    sweep, seeds = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 3
    duration = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    atlas.connectome()
    r = run(sweep, MODES[sweep], seeds, duration)
    Path("output").mkdir(exist_ok=True)
    Path(f"output/isp_{sweep}_{seeds}s_{int(duration)}.json").write_text(json.dumps(
        {"grid": GRIDS[sweep].tolist(), "columns": COLUMNS, "seeds": seeds, "duration": duration,
         "modes": {m: a.tolist() for m, a in r.items()}}))
