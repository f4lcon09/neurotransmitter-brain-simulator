"""The six mechanisms at 10, 20 and 30%: does a result depend on the size we chose?

No source gives the size of these changes; 20% is our choice (docs/handoff/016). This runs the
same change smaller and larger, in the whole brain. `python -m brain_executor sizes`.
"""
import base64

import numpy as np

from . import atlas
from .eeg_check import BASE
from .local import MECHANISMS
from .measures import BANDS, regional, summarize
from .model import normalize_rows, simulate
from .run import DT, FS, ISP_SETTLE, MOVIE_FS, _parallel, options, scenario_values

SIZES = (10, 20, 30)
SCENARIO_SIZE = 20  # what the scenario files use
FILE = "sizes.json"
METRICS = ("peak_hz", "sd_mv", *BANDS)


def changed(mechanism):
    """(parameter, its value at each size): the direction comes from the scenario, scaled to each size."""
    rest, new = scenario_values(BASE), scenario_values(mechanism, BASE)
    names = [k for k in rest if new[k] != rest[k]]
    if len(names) != 1:
        raise ValueError(f"{mechanism}: expected one changed parameter, found {names}")
    share = new[names[0]] / rest[names[0]] - 1
    if abs(abs(share) * 100 - SCENARIO_SIZE) > 1e-6:
        raise ValueError(f"{mechanism}: changes {share:.1%}, not {SCENARIO_SIZE}%")
    # The scenario's own number at 20%, so that it repeats `compare` exactly.
    return names[0], [new[names[0]] if s == SCENARIO_SIZE else rest[names[0]] * (1 + np.sign(share) * s / 100) for s in SIZES]


def _job(job):
    mechanism, seconds, seed = job
    name, steps = changed(mechanism)
    v = scenario_values(BASE)
    shape = (len(SIZES), 100)
    v["r0"] = np.full(shape, float(v["r0"]))  # gives the batch its shape
    v[name] = np.repeat(np.array(steps, float)[:, None], shape[1], axis=1)
    out = simulate(v, normalize_rows(atlas.connectome()), seconds, ISP_SETTLE, seed, DT, FS, **options(scenario_values(BASE)))
    rows = []
    for i in range(len(SIZES)):
        whole, parts = summarize(out[:, i], FS), regional(out[:, i], FS)
        movie = (out[: 4 * FS, i][:: FS // MOVIE_FS] - out[:, i].mean(0)) if seed == 0 else None
        rows.append(({m: float(whole[m]) for m in METRICS}, {m: parts[m] for m in ("peak_hz", "sd_mv")}, movie))
    return rows


def run(seconds=60, seeds=3):
    """{mechanism: {size: {"runs": metrics per repetition, "region_hz", "region_mv", "top_mv", "movie"}}}"""
    results = _parallel(_job, [(n, seconds, s) for n in MECHANISMS for s in range(seeds)])
    out = {"seconds": seconds, "seeds": seeds, "values": {n: [float(x) for x in changed(n)[1]] for n in MECHANISMS}, "runs": {}}
    for i, n in enumerate(MECHANISMS):
        repeats = results[i * seeds:(i + 1) * seeds]
        out["runs"][n] = {}
        for k, size in enumerate(SIZES):
            rows = [r[k] for r in repeats]
            movie = rows[0][2]
            top = float(np.abs(movie).max())
            out["runs"][n][str(size)] = {"runs": {m: [r[0][m] for r in rows] for m in METRICS},
                "region_hz": np.mean([r[1]["peak_hz"] for r in rows], 0).round(3).tolist(), "region_mv": np.mean([r[1]["sd_mv"] for r in rows], 0).round(3).tolist(),
                "top_mv": round(top, 2), "movie": base64.b64encode(np.round(movie / top * 127).astype("i1").tobytes()).decode()}
    return out
