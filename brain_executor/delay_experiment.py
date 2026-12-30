"""Experiment 005: conduction delays on the v0 single-rhythm model.

Run: python -m brain_executor.delay_experiment {uniform|distance|alpha} [--seeds N]
Writes JSON to output/ (git-ignored). Whole-ms delays at dt = 1 ms.
"""
import argparse
import json
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from . import atlas
from .measures import summarize
from .model import delay_steps, normalize_rows, simulate
from .params import Param
from .run import FS, METRICS, regional_values
from .params import load_scenario

DT = 1e-3
ALPHA, BETA = 0.5, 0.25
UNIFORM_MS = (0, 2, 5, 10, 15, 20)
# Conduction velocities in m/s. Only 8 has a source (the PRIOR of Williams 2023, not a
# result); the others are exploratory, not sourced.
VELOCITIES = (2.0, 4.0, 8.0, 16.0)
ALPHA_GRID = np.round(np.arange(0, 1.01, 0.1), 2)

# New parameters go through Param. Read depth of both papers: the abstract plus parts of the
# full text, read through a page-summarising tool, so "passages" at best; never "full text".
DELAY_PARAMS = {
    "velocity_m_s": Param(8.0, 1.1, 16.0, "passages", "https://doi.org/10.1016/j.neuroimage.2023.120318",
                          "8 m/s is the PRIOR mean (SD 2) of Williams 2023, not an estimate; 1.1 to 7.4 m/s are literature "
                          "central values quoted there; 16 and values other than 8 are exploratory, not sourced."),
    "uniform_delay_ms": Param(10.0, 0.0, 20.0, "hypothesis", "this experiment",
                              "Williams 2023 isochronous posterior mean 9.5 ms is for a different model (Wilson-Cowan, MEG, "
                              "148 regions); the grid 0 to 20 ms is ours."),
}


def _job(job):
    kind, duration, discard, seed, setting = job
    start = time.time()
    scenario = load_scenario("typical")
    base = regional_values(scenario)
    weights = normalize_rows(atlas.connectome())
    if kind == "alpha":
        grid, steps = ALPHA_GRID, setting["steps"]
        values = base | {"beta": BETA, "alpha": grid[:, None]}
    else:
        grid, steps = [ALPHA], setting["steps"]
        values = base | {"beta": BETA, "alpha": ALPHA}
    if isinstance(steps, list):
        steps = np.array(steps)
    out = simulate(values, weights, duration, discard, seed, DT, FS, delays=steps)
    n = out.shape[1]
    rows = [summarize(out[:, i], FS) for i in range(n)]
    return {"seed": seed, "setting": setting["label"], "seconds": time.time() - start,
            "metrics": [[r[m] for m in METRICS] for r in rows]}


def _settings(kind, ms_list=UNIFORM_MS, velocities=VELOCITIES):
    if kind == "uniform":
        return [{"label": f"{ms} ms", "steps": int(delay_steps(ms / 1000, DT))} for ms in ms_list]
    if kind == "distance":
        d = atlas.distances()
        return [{"label": f"{v:g} m/s", "steps": delay_steps(d / 1000 / v, DT).tolist()} for v in velocities]
    raise ValueError(kind)


def describe_distance():
    d = atlas.distances()
    w = atlas.connectome()
    iu = np.triu_indices(100, 1)
    out = {}
    for v in VELOCITIES:
        ms = d / v  # mm / (m/s) = ms
        steps = delay_steps(ms / 1000, DT)
        wn = normalize_rows(w)
        out[f"{v:g}"] = {
            "all_pairs_ms_min_median_max": [float(ms[iu].min()), float(np.median(ms[iu])), float(ms[iu].max())],
            "connected_pairs_ms_min_median_max": [float(x) for x in
                                                  (ms[iu][w[iu] > 0].min(), np.median(ms[iu][w[iu] > 0]), ms[iu][w[iu] > 0].max())],
            "weight_averaged_ms": float((wn * ms).sum() / wn.sum()),
            "rounded_steps_weight_averaged": float((wn * steps).sum() / wn.sum()),
        }
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("kind", choices=("uniform", "distance", "alpha"))
    p.add_argument("--seeds", type=int, default=3)
    p.add_argument("--seconds", type=float, default=60)
    p.add_argument("--steps-ms", type=int, default=None, help="alpha sweep: uniform delay in ms (0 = none)")
    p.add_argument("--velocity", type=float, default=None, help="alpha sweep: distance delays at this m/s")
    p.add_argument("--ms-list", type=int, nargs="+", default=list(UNIFORM_MS), help="uniform sweep delays in ms")
    p.add_argument("--velocities", type=float, nargs="+", default=list(VELOCITIES))
    p.add_argument("--tag", default="")
    p.add_argument("--out", type=Path, default=Path("output"))
    a = p.parse_args()
    if a.kind == "alpha":
        d = atlas.distances()
        sets = [{"label": "none", "steps": None}]
        if a.steps_ms is not None:
            sets.append({"label": f"uniform {a.steps_ms} ms", "steps": int(delay_steps(a.steps_ms / 1000, DT))})
        if a.velocity:
            sets.append({"label": f"distance {a.velocity:g} m/s", "steps": delay_steps(d / 1000 / a.velocity, DT).tolist()})
    else:
        sets = _settings(a.kind, a.ms_list, a.velocities)
    jobs = [(a.kind, a.seconds, 10, s, st) for st in sets for s in range(a.seeds)]
    results = []
    with ProcessPoolExecutor(2) as pool:
        for r in pool.map(_job, jobs):
            results.append(r)
            print(f"{a.kind} {r['setting']} seed {r['seed']} done in {r['seconds']:.0f} s", flush=True)
    a.out.mkdir(exist_ok=True)
    tag = a.kind + (f"_{a.steps_ms}ms" if a.steps_ms is not None else "") + (f"_{a.velocity:g}" if a.velocity else "") + a.tag
    (a.out / f"delays_{tag}.json").write_text(json.dumps({"metrics": METRICS, "alpha_grid": ALPHA_GRID.tolist(), "results": results}))


if __name__ == "__main__":
    main()
