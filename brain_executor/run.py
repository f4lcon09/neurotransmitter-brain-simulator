"""Run scenarios and the parameter sweeps of the paper."""
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from . import atlas
from .measures import BANDS, regional, summarize
from .model import delay_steps, normalize_rows, receptor_gain, simulate
from .params import ISP, NAMES, load_scenario

FS = 200
MOVIE_FS = 50  # frames per second of simulated time kept for the 3D page
METRICS = ("peak_hz", "sd_mv", "aperiodic_slope", "integration", "metastability",
           "pair_locking", "pair_control", "segregation", *BANDS)
# name -> (swept parameter, values, fixed parameters, transitions reported in the paper)
SWEEPS = {
    "alpha": ("alpha", np.round(np.arange(0, 1.01, 0.1), 2), {"beta": 0.25}, (0.3, 0.8)),
    "beta": ("beta", np.round(np.arange(0, 0.51, 0.05), 2), {"alpha": 0.5}, (0.1,)),
    "r0": ("r0", np.round(np.arange(0, 1.01, 0.1), 2), {"alpha": 0.6, "beta": 0.4}, (0.33,)),
}


DT = 1e-3
ISP_SETTLE = 100  # seconds discarded so that the adapting inhibition settles


def scenario_values(name, base=None):
    """Numbers of a scenario. With `base`, its changes are applied to that scenario instead of
    the typical one, in the same proportion (alpha stops at 1, the top of the explored range)."""
    v = load_scenario(name).values()
    if base is None or name == base:
        return v
    typical, out = load_scenario("typical").values(), load_scenario(base).values()
    for k in NAMES:
        if v[k] != typical[k]:
            out[k] = out[k] * v[k] / typical[k] if typical[k] else v[k]
    out["alpha"] = min(out["alpha"], 1.0)
    return out


def options(v):
    """Delay and plasticity arguments of `simulate` for scenarios that have them."""
    out = {}
    if "velocity_m_s" in v:
        out["delays"] = delay_steps(atlas.distances() / 1000 / v["velocity_m_s"], DT)
    if ISP <= set(v):
        out["isp"] = {"rho": v["isp_rho"], "tau": v["isp_tau"], "bound": v["isp_bound"], "c4_min": v["c4_min"]}
    return out


def regional_values(scenario):
    """Scenario numbers with alpha and beta spread over regions by A4B2 density."""
    v = scenario if isinstance(scenario, dict) else scenario.values()
    if v["k_receptor"]:
        z = atlas.a4b2_z()
        for name in ("alpha", "beta"):
            v[name] = receptor_gain(v[name], v["k_receptor"], z)
    return v


def _scenario_job(job):
    name, duration, discard, seed, base = job
    weights = normalize_rows(atlas.connectome())
    values = scenario_values(name, base)
    extra = options(values)
    v = simulate(regional_values(values), weights, duration, max(discard, ISP_SETTLE) if "isp" in extra else discard, seed, DT, FS, **extra)[:, 0]
    movie = v[: 4 * FS, :][::FS // MOVIE_FS] - v.mean(0) if seed == 0 else None
    return summarize(v, FS) | {"trace": v[: 4 * FS, ::25] if seed == 0 else None, "regional": regional(v, FS), "movie": movie}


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


def run_scenarios(names, duration=60, discard=10, seeds=3, base=None):
    # Scenarios with the same numbers (two conditions, one mechanism) are simulated once.
    key = {n: tuple(sorted(scenario_values(n, base).items())) for n in names}
    first = {}
    for n in names:
        first.setdefault(key[n], n)
    distinct = list(first.values())
    results = _parallel(_scenario_job, [(n, duration, discard, s, base) for n in distinct for s in range(seeds)])
    runs = {n: results[i * seeds:(i + 1) * seeds] for i, n in enumerate(distinct)}
    return {n: runs[first[key[n]]] for n in names}


def regional_results(results):
    """What the 3D page shows: seed means per region, and four seconds of the first seed."""
    out = {}
    for name, runs in results.items():
        out[name] = {m: np.mean([r["regional"][m] for r in runs], 0).round(3).tolist() for m in runs[0]["regional"]}
        out[name]["movie"] = runs[0]["movie"].round(1).tolist()
    return {"seeds": len(runs), "movie_fs": MOVIE_FS, "scenarios": out}


def run_sweeps(names=tuple(SWEEPS), duration=60, discard=10, seeds=3, dt=1e-3):
    """{name: array (seeds, grid, metrics)}"""
    results = _parallel(_sweep_job, [(n, duration, discard, s, dt) for n in names for s in range(seeds)])
    return {n: np.stack(results[i * seeds:(i + 1) * seeds]) for i, n in enumerate(names)}
