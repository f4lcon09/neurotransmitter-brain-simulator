"""Run scenarios and the parameter sweeps of the paper."""
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from . import atlas
from .measures import summarize
from .model import normalize_rows, receptor_gain, simulate
from .params import load_scenario

FS = 200
METRICS = ("peak_hz", "sd_mv", "aperiodic_slope", "integration", "metastability",
           "pair_locking", "pair_control", "segregation")
# name -> (swept parameter, values, fixed parameters, transitions reported in the paper)
SWEEPS = {
    "alpha": ("alpha", np.round(np.arange(0, 1.01, 0.1), 2), {"beta": 0.25}, (0.3, 0.8)),
    "beta": ("beta", np.round(np.arange(0, 0.51, 0.05), 2), {"alpha": 0.5}, (0.1,)),
    "r0": ("r0", np.round(np.arange(0, 1.01, 0.1), 2), {"alpha": 0.6, "beta": 0.4}, (0.33,)),
}


def regional_values(scenario):
    """Scenario numbers with alpha and beta spread over regions by A4B2 density."""
    v = scenario.values()
    if v["k_receptor"]:
        z = atlas.a4b2_z()
        for name in ("alpha", "beta"):
            v[name] = receptor_gain(v[name], v["k_receptor"], z)
    return v


def _scenario_job(job):
    name, duration, discard, seed = job
    weights = normalize_rows(atlas.connectome())
    v = simulate(regional_values(load_scenario(name)), weights, duration, discard, seed, fs=FS)[:, 0]
    return summarize(v, FS) | {"trace": v[: 4 * FS, ::25] if seed == 0 else None}


def _sweep_job(job):
    name, duration, discard, seed, dt = job
    parameter, grid, fixed, _ = SWEEPS[name]
    values = load_scenario("typical").values() | fixed | {parameter: grid[:, None]}
    out = simulate(values, normalize_rows(atlas.connectome()), duration, discard, seed, dt, FS)
    rows = [summarize(out[:, i], FS) for i in range(len(grid))]
    return np.array([[r[m] for m in METRICS] for r in rows])


def _parallel(function, jobs):
    # One numpy thread per process: the matrices are small and threads would compete.
    for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ.setdefault(k, "1")
    with ProcessPoolExecutor(min(len(jobs), max(1, (os.cpu_count() or 2) // 2))) as pool:
        return list(pool.map(function, jobs))


def run_scenarios(names, duration=60, discard=10, seeds=3):
    results = _parallel(_scenario_job, [(n, duration, discard, s) for n in names for s in range(seeds)])
    return {n: results[i * seeds:(i + 1) * seeds] for i, n in enumerate(names)}


def run_sweeps(names=tuple(SWEEPS), duration=60, discard=10, seeds=3, dt=1e-3):
    """{name: array (seeds, grid, metrics)}"""
    results = _parallel(_sweep_job, [(n, duration, discard, s, dt) for n in names for s in range(seeds)])
    return {n: np.stack(results[i * seeds:(i + 1) * seeds]) for i, n in enumerate(names)}
