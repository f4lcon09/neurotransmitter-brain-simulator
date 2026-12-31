"""One mechanism changed in a single network, with the rest of the brain at experimental rest.

An experiment of our model, not a finding about people: no source gives a size for a change in
one network. It uses the same 20% as the mechanism scenarios. `python -m brain_executor local`.
"""
import base64

import numpy as np

from . import atlas, surface
from .eeg_check import BASE, SMALLEST
from .measures import regional
from .model import normalize_rows, simulate
from .params import load_scenario
from .run import DT, FS, ISP_SETTLE, MOVIE_FS, _parallel, options, scenario_values

NETS = ("Vis", "SomMot", "DorsAttn", "SalVentAttn", "Limbic", "Cont", "Default")
MECHANISMS = ("gaba-lower", "gaba-higher", "glutamate-lower", "glutamate-higher", "noradrenaline-lower", "noradrenaline-higher")
TINY = 1e-3  # control: a change too small to matter, to see how much two runs differ by themselves
CONTROL = "control"
FILE = "local.json"
MEASURES = {"peak_hz": SMALLEST["peak_hz"], "sd_mv": 0.5}


def members():
    """(networks, regions): which regions belong to each network, in the order of NETS."""
    return np.array([[name.split("_")[2] == net for name in surface.region_names()] for net in NETS])


def changed(mechanism, inside):
    """Numbers of the model for a batch: the changed parameter only inside each row of `inside`."""
    v = scenario_values(BASE)
    if mechanism == CONTROL:
        new = v | {"B": v["B"] * (1 + TINY)}
    else:
        new = scenario_values(mechanism, BASE)
    names = [k for k in v if new[k] != v[k]]
    if len(names) != 1:
        raise ValueError(f"{mechanism}: expected one changed parameter, found {names}")
    out = dict(v)
    out["r0"] = np.full(inside.shape, float(v["r0"]))  # gives the batch its shape
    out[names[0]] = np.where(inside, new[names[0]], v[names[0]]).astype(float)
    return out


def _job(job):
    mechanism, seconds, seed = job
    inside = members()
    if mechanism == CONTROL:
        inside = np.vstack([np.zeros(inside.shape[1], bool), inside])  # first row: plain rest, same noise
    out = simulate(changed(mechanism, inside), normalize_rows(atlas.connectome()), seconds, ISP_SETTLE, seed, DT, FS, **options(scenario_values(BASE)))
    measures = [regional(out[:, i], FS) for i in range(len(inside))]
    movie = (out[: 4 * FS][:: FS // MOVIE_FS] - out.mean(0)) if seed == 0 else None
    return {m: np.array([r[m] for r in measures]) for m in MEASURES}, movie


def moved(runs, rest):
    """Per region: 1 up, -1 down, 0 when the repetitions overlap or the change is tiny. Same rule as the lab.
    runs: {measure: (seeds, regions)}."""
    out = {}
    for m, smallest in MEASURES.items():
        a, b = runs[m], rest[m]
        apart = (a.min(0) > b.max(0)) | (a.max(0) < b.min(0))
        step = a.mean(0) - b.mean(0)
        out[m] = np.where(apart & (np.abs(step) >= smallest), np.sign(step), 0).astype(int)
    return out


def run(seconds=60, seeds=3):
    """{"control": regions that seem to move by chance, "runs": {mechanism: {network: result}}}"""
    names = (CONTROL, *MECHANISMS)
    results = _parallel(_job, [(n, seconds, s) for n in names for s in range(seeds)])
    by = {n: results[i * seeds:(i + 1) * seeds] for i, n in enumerate(names)}
    at = lambda n, row: {m: np.stack([r[0][m][row] for r in by[n]]) for m in MEASURES}
    rest, inside = at(CONTROL, 0), members()
    chance = [moved(at(CONTROL, i + 1), rest) for i in range(len(NETS))]
    out = {"seconds": seconds, "seeds": seeds, "values": {n: str(load_scenario(n).values()) for n in (BASE, *MECHANISMS)},
           "rest": {m: rest[m].mean(0).round(3).tolist() for m in MEASURES},
           "control": {m: [int((c[m] != 0).sum()) for c in chance] for m in MEASURES}, "runs": {}}
    for n in MECHANISMS:
        out["runs"][n] = {}
        for i, net in enumerate(NETS):
            runs, movie = at(n, i), by[n][0][1][:, i]
            top = float(np.abs(movie).max())
            out["runs"][n][net] = {m: runs[m].mean(0).round(3).tolist() for m in MEASURES} | {
                "moved": {m: x.tolist() for m, x in moved(runs, rest).items()}, "inside": np.flatnonzero(inside[i]).tolist(),
                "top_mv": round(top, 2), "movie": base64.b64encode(np.round(movie / top * 127).astype("i1").tobytes()).decode()}
    return out
