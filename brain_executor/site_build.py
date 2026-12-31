"""Public demo: static pages with results already computed. `python -m brain_executor site`.

Reads what `compare` saved, so the page and the reports show the same numbers. The result
goes to output/site and is never committed: it is derived from data whose license asks for
credit, non-commercial use and the same license.
"""
import base64
import json
import shutil
from pathlib import Path

import numpy as np

from . import atlas, cortex, eeg_check, lemon, local, sizes, surface
from .measures import BANDS
from .params import load_scenario
from .run import scenario_values

SOURCE = Path(__file__).parent / "site"
BASE = eeg_check.BASE
MECHANISMS = (("gaba", "gaba-lower", "gaba-higher"), ("glutamate", "glutamate-lower", "glutamate-higher"),
              ("noradrenaline", "noradrenaline-lower", "noradrenaline-higher"))
MORE = ("acetylcholine-2021", "nicotine-2023", "deep-sleep")
CONDITIONS = (("autism", ("autism-gaba-lower", "autism-glutamate-higher")),
              ("down", ("down-inhibition-lower", "down-inhibition-higher", "down-noradrenaline-lower")),
              ("bipolar", ("bipolar-glutamate-higher",)), ("borderline", ("borderline-hyperexcitation",)),
              ("older", ("older-adults",)), ("childhood", ("childhood-frontal", "childhood-parietal")))
SMALLEST = eeg_check.SMALLEST | {"sd_mv": 0.5}  # smaller changes are described as none; our choice
WAVE_REGION = 20  # shown until the visitor picks one
PEOPLE_FILE = "people.json"  # group numbers of `lemon`; no single person is ever read here
# Counts and the ranking against each person are not in people.json: docs/handoff/027 (measured 2026-12-31).
# Alpha: lowest share by another way of computing (docs/handoff/029), and share of 4 to 30 Hz (027).
PEOPLE = {"men": 28, "women": 12, "p50": 44.04, "alpha_low": 35.6, "alpha_mid": 56.5}
AGES_FILE = "ages.json"  # group numbers of `lemon --ages`, docs/handoff/028
LINKS = 5  # strongest connections shown per region


def knobs():
    """What each button really changes: {mechanism: {parameter: [value at rest, {size: new value}]}}, for the words beside it."""
    rest, out = scenario_values(BASE), {}
    for name in sizes.MECHANISMS:
        parameter, values = sizes.changed(name)
        out[name] = {parameter: [rest[parameter], dict(zip(sizes.SIZES, map(float, values)))]}
    for name in MORE:
        new = scenario_values(name, BASE)
        out[name] = {k: [rest[k], {sizes.SCENARIO_SIZE: float(new[k])}] for k in rest if new[k] != rest[k]}
    return out


def strongest_links(weights, count=LINKS):
    """[[region, ...]] strongest first. Measured group map (Hansen 2022), not a simulation result.

    Which regions keep the same rhythm in the simulation is not shown on purpose: the closest
    partners of a region change from one repetition to the next (docs/handoff/021).
    """
    w = np.array(weights, float)
    np.fill_diagonal(w, 0)
    order = np.argsort(-w, axis=1, kind="stable")[:, :count]
    return [[int(j) for j in row if w[i, j] > 0] for i, row in enumerate(order)]


def differences(runs, reference):
    """{metric: "up" | "down"} for changes that separate every repetition and are not tiny."""
    out = {}
    for m in ("peak_hz", "sd_mv"):
        a, b = runs[m], reference[m]
        if (min(a) > max(b) or max(a) < min(b)) and abs(np.mean(a) - np.mean(b)) >= SMALLEST[m]:
            out[m] = "up" if np.mean(a) > np.mean(b) else "down"
    return out


def site_data(folder):
    try:
        saved = json.loads((folder / eeg_check.FILE).read_text(encoding="utf-8"))
        regions = json.loads((folder / "rest_regions.json").read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise FileNotFoundError(f"{error.filename} missing; run: python -m brain_executor compare") from None
    verdicts, runs = eeg_check.saved(folder), {n: d["runs"] for n, d in saved["scenarios"].items()}
    shown = [BASE, *(n for _, low, high in MECHANISMS for n in (low, high)), *MORE]
    listed = [n for _, names in CONDITIONS for n in names]
    for name in {*shown, *listed}:
        if name not in runs or saved["scenarios"][name]["values"] != eeg_check.scenario_values(name, BASE) or (name in eeg_check.EXPECTED and name not in verdicts):
            raise ValueError(f"{name}: results are missing or old; run: python -m brain_executor compare")

    def entry(name):
        s = load_scenario(name)
        e = eeg_check.EXPECTED.get(name)
        out = {k: getattr(s, k) for k in ("title_pt", "title_en", "caveat_pt", "caveat_en")}
        out |= {"read": s.direction_read, "sources": list(s.sources), "mean": {m: round(float(np.mean(v)), 3) for m, v in runs[name].items()}}
        if name in shown:
            movie = np.array(regions["scenarios"][name]["movie"])
            top = float(np.abs(movie).max())
            out |= {"change": differences(runs[name], runs[BASE]), "top_mv": round(top, 2),
                    "region_hz": np.round(regions["scenarios"][name]["peak_hz"], 1).tolist(), "region_mv": np.round(regions["scenarios"][name]["sd_mv"], 1).tolist(),
                    "movie": base64.b64encode(np.round(movie / top * 127).astype("i1").tobytes()).decode()}
        if e:
            out["check"] = {"status": verdicts[name]["status"], "items": verdicts[name]["items"], "read": e["read"], "sources": e["sources"],
                            "note_pt": e["note_pt"], "note_en": e["note_en"]}
        return out

    return {"base": BASE, "mechanisms": MECHANISMS, "more": MORE, "conditions": CONDITIONS, "movie_fs": regions["movie_fs"], "seeds": saved["seeds"],
            "seconds": saved["seconds"], "wave_region": WAVE_REGION, "size_percent": sizes.SCENARIO_SIZE, "knobs": knobs(), "names": surface.region_names(), "points": cortex.region_points().round(3).tolist(), "links": strongest_links(atlas.connectome()),
            "smallest": SMALLEST, "scenarios": {n: entry(n) for n in dict.fromkeys([*shown, *listed])}}


def people_data(folder, model, alpha_high):
    """Eyes closed, middle half of the group per band, for the chart next to the model at rest."""
    path = folder / PEOPLE_FILE
    if not path.exists():
        raise FileNotFoundError(f"{path} missing; run: python -m brain_executor lemon --data FOLDER")
    saved = json.loads(path.read_text(encoding="utf-8"))
    group = saved["groups"]["EC"]
    # The page says "above all of them" and gives the two counts, which come from the record of this very measure.
    if saved["people"] != PEOPLE["men"] + PEOPLE["women"] or group["alpha_pct"]["p50"] != PEOPLE["p50"] or model["alpha_pct"] <= group["alpha_pct"]["p95"]:
        raise ValueError(f"{path} is not the measure of docs/handoff/027; review the sentences about people in the site")
    young, old = saved["ages"].split("-")
    return {"n": saved["people"], "men": PEOPLE["men"], "women": PEOPLE["women"], "from": int(young), "to": int(old), "alpha_low": PEOPLE["alpha_low"], "alpha_high": alpha_high, "alpha_mid": PEOPLE["alpha_mid"], "peak": group["alpha_peak_hz"]["p50"], "peak_n": group["alpha_peak_hz"]["n"],
            "bands": {b: [group[b][q] for q in ("p25", "p50", "p75")] for b in BANDS}}


def ages_data(folder, rest, older):
    """Young and older people next to rest and the older-adults scenario: only the main rhythm agrees."""
    path = folder / AGES_FILE
    if not path.exists():
        raise FileNotFoundError(f"{path} missing; run: python -m brain_executor lemon --data FOLDER --ages CSV")
    group = json.loads(path.read_text(encoding="utf-8"))["all"]
    pairs = {"peak_hz": "alpha_peak_hz", "theta_pct": "theta_pct", "beta_pct": "beta_pct", "alpha_pct": "alpha_pct"}
    change = {m: older[m] - rest[m] for m in pairs}
    # What the page says in words. Another measure or model must not keep the same words.
    if not (group["alpha_peak_hz"]["change"] < 0 > change["peak_hz"] and group["theta_pct"]["high"] < 0 < change["theta_pct"]
            and group["beta_pct"]["low"] > 0 > change["beta_pct"] and group["alpha_pct"]["low"] < 0 < group["alpha_pct"]["high"]
            and abs(group["alpha_peak_hz"]["high"]) < .05 and group["delta_pct"]["high"] < 0 < group["gamma_pct"]["low"]
            and max(abs(older[m] - rest[m]) for m in ("delta_pct", "gamma_pct")) < .5):
        raise ValueError(f"{path} or the model changed direction; review the note about older adults in the site (docs/handoff/028)")
    span = lambda ages: [int(ages[0].split("-")[0]), int(ages[-1].split("-")[1])]
    return {"scenario": "older-adults", "edges": [group["delta_pct"]["change"], group["gamma_pct"]["change"]], "n": group["theta_pct"]["n"], "peak_n": group["alpha_peak_hz"]["n"], "young": span(lemon.YOUNG), "older": span(lemon.OLDER),
            "rows": [[m, [group[p]["young"], group[p]["older"]], [rest[m], older[m]]] for m, p in pairs.items()]}


def local_data(folder):
    """(summary for the page, {network number: its results}): one mechanism changed in one network."""
    path = folder / local.FILE
    if not path.exists():
        raise FileNotFoundError(f"{path} missing; run: python -m brain_executor local")
    saved = json.loads(path.read_text(encoding="utf-8"))
    if saved["values"] != {n: str(load_scenario(n).values()) for n in saved["values"]}:
        raise ValueError(f"{path} is old; run: python -m brain_executor local")
    rest, files = {m: np.array(v) for m, v in saved["rest"].items()}, {}
    for number, net in enumerate(local.NETS, 1):
        files[number] = {}
        for name, nets in saved["runs"].items():
            r, inside = nets[net], np.isin(np.arange(100), nets[net]["inside"])
            hit = (np.array(r["moved"]["peak_hz"]) != 0) | (np.array(r["moved"]["sd_mv"]) != 0)
            now = {m: np.array(r[m]) for m in local.MEASURES}
            side = lambda where: {m: [round(float(rest[m][where].mean()), 3), round(float(now[m][where].mean()), 3)] for m in local.MEASURES}
            files[number][name] = {"inside": side(inside), "outside": side(~inside), "reached": (np.flatnonzero(hit & ~inside) + 1).tolist(), "kept": int((~hit & inside).sum()),
                                   "region_hz": now["peak_hz"].round(1).tolist(), "region_mv": now["sd_mv"].round(1).tolist(), "top_mv": r["top_mv"], "movie": r["movie"]}
    chance = [max(pair) for pair in zip(*saved["control"].values())]
    return {"seeds": saved["seeds"], "seconds": saved["seconds"], "chance": max(chance)}, files


def size_data(folder):
    """(summary for the page, {size: results}): each mechanism smaller and larger than in its scenario."""
    path = folder / sizes.FILE
    if not path.exists():
        raise FileNotFoundError(f"{path} missing; run: python -m brain_executor sizes")
    saved = json.loads(path.read_text(encoding="utf-8"))
    rest = json.loads((folder / eeg_check.FILE).read_text(encoding="utf-8"))["scenarios"]
    if saved["values"] != {n: [float(x) for x in sizes.changed(n)[1]] for n in sizes.MECHANISMS}:
        raise ValueError(f"{path} is old; run: python -m brain_executor sizes")
    summary, files = {}, {s: {} for s in sizes.SIZES if s != sizes.SCENARIO_SIZE}
    for name, by_size in saved["runs"].items():
        # Same change, same noise: 20% must repeat `compare` (saved with 4 decimals), or the sizes cannot be read together.
        again = by_size[str(sizes.SCENARIO_SIZE)]["runs"]
        if any(not np.allclose(again[m], rest[name]["runs"][m], rtol=0, atol=1e-4) for m in ("peak_hz", "sd_mv")):
            raise ValueError(f"{path}: {name} at {sizes.SCENARIO_SIZE}% differs from compare; run both again")
        summary[name] = {}
        for size in sizes.SIZES:
            r = by_size[str(size)]
            mean = {m: round(float(np.mean(v)), 3) for m, v in r["runs"].items()}
            change = differences(r["runs"], rest[BASE]["runs"])
            summary[name][size] = {"peak_hz": mean["peak_hz"], "sd_mv": mean["sd_mv"], "change": change}
            if size in files:
                files[size][name] = {"mean": mean, "change": change, "region_hz": np.round(r["region_hz"], 1).tolist(), "region_mv": np.round(r["region_mv"], 1).tolist(),
                                     "top_mv": r["top_mv"], "movie": r["movie"]}
    return summary, files


def build(folder):
    """Writes the pages to folder/site and returns that path."""
    summary, files = local_data(folder)
    by_size, size_files = size_data(folder)
    base = site_data(folder)
    ages = ages_data(folder, *(base["scenarios"][n]["mean"] for n in (BASE, "older-adults")))
    alpha_high = next(people[0] for m, people, _ in ages["rows"] if m == "alpha_pct")  # the larger young group
    people = people_data(folder, base["scenarios"][BASE]["mean"], alpha_high)
    data = json.dumps(base | {"local": summary, "sizes": by_size, "people": people, "ages": ages}, ensure_ascii=False)
    out = folder / "site"
    shutil.copytree(SOURCE, out, dirs_exist_ok=True)
    (out / "data.json").write_text(data, encoding="utf-8")
    from .ask_build import SOURCE as ask, guard  # the page checks a question before it leaves the browser
    shutil.copy(ask / "checks.js", out / "checks.js")
    (out / "guard.json").write_text(json.dumps(guard(), ensure_ascii=False), encoding="utf-8")
    for number, results in files.items():
        (out / f"local-{number}.json").write_text(json.dumps(results), encoding="utf-8")
    for size, results in size_files.items():
        (out / f"size-{size}.json").write_text(json.dumps(results), encoding="utf-8")
    (out / "brain.bin").unlink(missing_ok=True)  # name used until docs/handoff/022
    (out / "brain.bin.gz").write_bytes(cortex.brain_bytes())
    shutil.copy(Path(__file__).parent / "DATA-LICENSE.txt", out / "data-license.txt")  # the JSON files derive from the Hansen 2022 map
    shutil.copy(cortex.DATA_DIR / cortex.LICENSE, out / cortex.LICENSE)  # must travel with the shape
    return out
