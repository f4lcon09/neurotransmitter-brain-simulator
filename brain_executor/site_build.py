"""Public demo: static pages with results already computed. `python -m brain_executor site`.

Reads what `compare` saved, so the page and the reports show the same numbers. The result
goes to output/site and is never committed: it is derived from data whose license asks for
credit, non-commercial use and the same license.
"""
import base64
import json
import shutil
import struct
from pathlib import Path

import numpy as np

from . import atlas, eeg_check, surface
from .params import load_scenario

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
LINKS = 5  # strongest connections shown per region


def corner_labels(folder=surface.DATA_DIR):
    """Region of each vertex, 0 = no cortex."""
    index = {name: i for i, name in enumerate(surface.region_names(folder), 1)}
    out = []
    for hemi in ("lh", "rh"):
        names = surface.read_annot(surface._read(f"{hemi}.Schaefer2018_100Parcels_7Networks_order.annot", folder))
        out.append(np.array([index.get(x, 0) for x in names]))
    return np.concatenate(out)


def smooth_borders(faces, label, rounds=4):
    """(labels, weights), both (faces, 3 candidates[, 3 corners]).

    Region borders follow triangle edges, which looks like a saw. Averaging "how much of each
    region is here" over neighbors gives a soft border for the page to draw inside triangles.
    Drawing only: the simulation has one value per region.
    """
    n = len(label)
    w = np.zeros((n, label.max() + 1), np.float32)
    w[np.arange(n), label] = 1
    pairs = np.unique(np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), axis=1), axis=0)
    both = np.concatenate([pairs, pairs[:, ::-1]])
    both = both[np.argsort(both[:, 0], kind="stable")]
    first = np.flatnonzero(np.r_[True, np.diff(both[:, 0]) > 0])
    count = np.diff(np.r_[first, len(both)])[:, None]
    for _ in range(rounds):
        w[both[first, 0]] = 0.5 * w[both[first, 0]] + 0.5 * np.add.reduceat(w[both[:, 1]], first, axis=0) / count
    corners = w[faces]  # (faces, 3 corners, regions)
    candidates = np.argsort(-corners.sum(1), axis=1, kind="stable")[:, :3]
    return candidates, np.take_along_axis(corners, candidates[:, None, :], 2).transpose(0, 2, 1)


def brain_bytes():
    """Little-endian: counts (2 uint32), vertices (int16, longest side = 32767), triangles (uint16), candidates and weights (uint8)."""
    points, faces, _ = surface.mesh()
    points = points - (points.min(0) + points.max(0)) / 2
    candidates, weights = smooth_borders(faces, corner_labels())
    return b"".join((struct.pack("<2I", len(points), len(faces)), np.round(points / np.abs(points).max() * 32767).astype("<i2").tobytes(),
                     faces.astype("<u2").tobytes(), candidates.astype("u1").tobytes(), np.round(weights * 255).astype("u1").tobytes()))


def region_points():
    """A spot on the surface of each region, near its middle: (100, 3), in brain.bin units."""
    points, faces, region = surface.mesh()
    center = (points.min(0) + points.max(0)) / 2
    middle = ((points - center) / np.abs(points - center).max())[faces].mean(1)
    out = []
    for i in range(1, 101):
        own = middle[region == i]
        out.append(own[np.linalg.norm(own - own.mean(0), axis=1).argmin()])
    return np.array(out)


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
            "seconds": saved["seconds"], "wave_region": WAVE_REGION, "size_percent": 20, "names": surface.region_names(), "points": region_points().round(3).tolist(), "links": strongest_links(atlas.connectome()),
            "smallest": SMALLEST, "scenarios": {n: entry(n) for n in dict.fromkeys([*shown, *listed])}}


def build(folder):
    """Writes the pages to folder/site and returns that path."""
    data = json.dumps(site_data(folder), ensure_ascii=False)
    out = folder / "site"
    shutil.copytree(SOURCE, out, dirs_exist_ok=True)
    (out / "data.json").write_text(data, encoding="utf-8")
    (out / "brain.bin").write_bytes(brain_bytes())
    return out
