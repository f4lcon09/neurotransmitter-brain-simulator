"""Folded brain shape for the public site: one volunteer's cortex with Schaefer 100 labels.

An average brain has no fine folds at any resolution, so the site draws one person's surface
(docs/handoff/022). Drawing only: the simulation has one value per region and group parameters.
The surface is read at the points of the fsaverage6 sphere through FreeSurfer's own alignment
(sphere.reg), so triangles and labels are the published ones and are never redrawn by hand.
"""
import base64
import gzip
import hashlib
import struct
import urllib.request
import zlib
from functools import lru_cache
from xml.etree import ElementTree

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.spatial import cKDTree

from . import surface
from .atlas import CENTROID_COMMIT, DATA_DIR

# ds000114, sub-04. The source dataset is CC0. The surfaces used here come from its fMRIPrep derivative, whose own
# "License" field is empty; the README of github.com/OpenNeuroDerivatives/OpenNeuroDerivatives, which gathers these
# datasets, says "Subdatasets are also CC0 unless otherwise indicated" (read on 2026-12-31).
PERSON = "https://openneuro-derivatives.s3.amazonaws.com/fmriprep/ds000114-fmriprep/sourcedata/freesurfer/sub-04/surf/"
LABELS = (f"https://raw.githubusercontent.com/ThomasYeoLab/CBIG/{CENTROID_COMMIT}/stable_projects/brain_parcellation/"
          "Schaefer2018_LocalGlobal/Parcellations/FreeSurfer5.3/fsaverage6/label/{}.Schaefer2018_100Parcels_7Networks_order.annot")
SPHERE = "https://templateflow.s3.amazonaws.com/tpl-fsaverage/"
LICENSE = "freesurfer-license.txt"
FILES = {
    "sub-04.lh.pial": (PERSON + "lh.pial", "b1fb0914e5a3ba933cca34fc524023ad8e95a682fdc88902918e6cbda2cc34e4"),
    "sub-04.rh.pial": (PERSON + "rh.pial", "ee7e6f83f19cad12201f3eabefa83cf7cf6d0f47ceb58d83a12f386ec18254a2"),
    "sub-04.lh.white": (PERSON + "lh.white", "44ee2e1ea7e4b27326050b76aab147fadea8904dae5f2feb2bd8f465113b9915"),
    "sub-04.rh.white": (PERSON + "rh.white", "c0c214e9d16e8655ba25affbd34b7ebd73e6584a65629f2257431ec890dc07ee"),
    "sub-04.lh.sphere.reg": (PERSON + "lh.sphere.reg", "4dcd2e028b4ac32db216b13c514e6d9a280541a63256c20347dd79eca361acf6"),
    "sub-04.rh.sphere.reg": (PERSON + "rh.sphere.reg", "0ebb2cc444f38f225dd8999f29ddb5764367c8c9c6fb2c82d97dfd71a0a44be8"),
    "fsaverage6.lh.annot": (LABELS.format("lh"), "5b6cf5f1da9b9900ad8b2785e595d27c1d6665ea541be02cd900d8cb2d523ecc"),
    "fsaverage6.rh.annot": (LABELS.format("rh"), "9728a5e58ecf7851e7ddd2739b90fc31c7bd234edc157fd6b9d58ecfef93b555"),
    "tpl-fsaverage_hemi-L_den-41k_sphere.surf.gii": (SPHERE + "tpl-fsaverage_hemi-L_den-41k_sphere.surf.gii", "f3826fb34c273ad26844d922853e7cf0121d5ed1594f79c2a3cd525a88239d66"),
    "tpl-fsaverage_hemi-R_den-41k_sphere.surf.gii": (SPHERE + "tpl-fsaverage_hemi-R_den-41k_sphere.surf.gii", "80558deca8e7efe1f092345effb1f099c0e5adfb48ca5e064145debceec780c2"),
    LICENSE: ("https://raw.githubusercontent.com/templateflow/tpl-fsaverage/master/LICENSE", "e3a413cf9a54cf351fafa50605dfa717080d820e324172407f1b9f376ae2a139"),
}
SOFT = 8  # rounds of border smoothing
MM = 8  # largest distance stored between the outer and the inner surface


def _checked(name, content):
    if hashlib.sha256(content).hexdigest() != FILES[name][1]:
        raise ValueError(f"{name}: content differs from the pinned version")
    return content


def fetch(folder=DATA_DIR):
    folder.mkdir(parents=True, exist_ok=True)
    new = [name for name in FILES if not (folder / name).exists()]
    for name in new:
        with urllib.request.urlopen(FILES[name][0], timeout=120) as r:
            content = _checked(name, r.read())
        (folder / name).write_bytes(content)
    return new


def ready(folder=DATA_DIR):
    return all((folder / name).exists() for name in FILES)


def _read(name, folder):
    if not (folder / name).exists():
        raise FileNotFoundError(f"{folder / name} missing; run: python -m brain_executor fetch")
    return _checked(name, (folder / name).read_bytes())


def read_sphere(content):
    """(points, triangles) of a TemplateFlow GIFTI surface."""
    arrays = {}
    for a in ElementTree.fromstring(content).iter("DataArray"):
        kind = {"NIFTI_TYPE_FLOAT32": "<f4", "NIFTI_TYPE_INT32": "<i4"}[a.get("DataType")]
        arrays[a.get("Intent")] = np.frombuffer(zlib.decompress(base64.b64decode(a.find("Data").text)), kind).reshape(int(a.get("Dim0")), 3)
    return arrays["NIFTI_INTENT_POINTSET"].astype(float), arrays["NIFTI_INTENT_TRIANGLE"]


def read_freesurfer(content):
    """(points, triangles) of a FreeSurfer binary surface (big-endian)."""
    if content[:3] != b"\xff\xff\xfe":
        raise ValueError("not a FreeSurfer triangle surface")
    at = content.index(b"\n\n", 3) + 2
    n, f = struct.unpack_from(">2i", content, at)
    return (np.frombuffer(content, ">f4", 3 * n, at + 8).reshape(-1, 3).astype(float),
            np.frombuffer(content, ">i4", 3 * f, at + 8 + 12 * n).reshape(-1, 3).astype(int))


def on_sphere(target, sphere, faces, values):
    """Values (one row per point of `sphere`) read at the target points, inside the triangle each one falls in."""
    target, sphere = (x / np.linalg.norm(x, axis=1, keepdims=True) for x in (target, sphere))
    near = cKDTree(sphere[faces].mean(1)).query(target, k=min(24, len(faces)), workers=-1)[1]
    best, weight, face = np.full(len(target), -np.inf), np.zeros((len(target), 3)), np.zeros(len(target), int)
    for f in near.T:
        a, b, c = (sphere[faces[f, j]] for j in range(3))
        w = np.stack([np.einsum("ij,ij->i", target, np.cross(x, y)) for x, y in ((b, c), (c, a), (a, b))], 1)
        total = w.sum(1)
        w /= np.where(np.abs(total) < 1e-15, 1, total)[:, None]
        better = w.min(1) > best
        best[better], weight[better], face[better] = w.min(1)[better], w[better], f[better]
    weight = np.clip(weight, 0, None)
    return np.einsum("ij,ijk->ik", weight / weight.sum(1, keepdims=True), values[faces[face]])


def normals(p, f):
    n, c = np.zeros_like(p), np.cross(p[f[:, 1]] - p[f[:, 0]], p[f[:, 2]] - p[f[:, 0]])
    for j in range(3):
        for k in range(3):
            n[:, k] += np.bincount(f[:, j], c[:, k], len(p))
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)


def openness(p, n, directions=110):
    """How much of the outside each point sees, 0 to 1, from 1 mm height maps in many directions. Shading only."""
    seen, total = np.zeros(len(p)), np.zeros(len(p))
    for i in range(directions):
        z, turn = 1 - (2 * i + 1) / directions, i * np.pi * (3 - 5 ** .5)
        d = np.array([np.cos(turn) * (1 - z * z) ** .5, np.sin(turn) * (1 - z * z) ** .5, z])
        u = np.cross(d, [0, 0, 1] if abs(z) < .9 else [1, 0, 0])
        u /= np.linalg.norm(u)
        x, y, h = np.round(p @ u).astype(int), np.round(p @ np.cross(d, u)).astype(int), p @ d
        x, y = x - x.min(), y - y.min()
        top = np.full((x.max() + 2, y.max() + 2), -1e9)
        np.maximum.at(top, (x, y), h)
        facing = np.clip(n @ d, 0, None)
        seen += facing * np.clip(1 - (top[x, y] - h - 1.5) / 3, 0, 1)
        total += facing
    return seen / np.maximum(total, 1e-9)


def soft_labels(faces, label, rounds=SOFT):
    """(regions, shares), both (points, 3): the three regions most present around each point, strongest first.

    Region borders follow triangle edges, which looks like a saw. Averaging "how much of each region is
    here" over neighbors gives a smooth line for the page to cut along.
    """
    n = len(label)
    pairs = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    pairs = np.concatenate([pairs, pairs[:, ::-1]])
    links = (coo_matrix((np.ones(len(pairs), np.float32), pairs.T), (n, n)).tocsr() > 0).astype(np.float32)
    walk = diags(1 / np.maximum(np.asarray(links.sum(1)).ravel(), 1)) @ links
    share = np.eye(max(label.max() + 1, 3), dtype=np.float32)[label]
    for _ in range(rounds):
        share = .5 * share + .5 * (walk @ share)
    regions = np.argsort(-share, 1, kind="stable")[:, :3]
    share = np.take_along_axis(share, regions, 1)
    return regions, share / share.sum(1, keepdims=True)


@lru_cache
def shape(folder=DATA_DIR):
    """Both halves: points, inner (white matter side), normals and openness per point; triangles of one half; labels."""
    index = {name: i for i, name in enumerate(surface.region_names(folder), 1)}
    halves, labels, places = [], [], []
    for side, hemi in (("L", "lh"), ("R", "rh")):
        target, faces = read_sphere(_read(f"tpl-fsaverage_hemi-{side}_den-41k_sphere.surf.gii", folder))
        pial, own = read_freesurfer(_read(f"sub-04.{hemi}.pial", folder))
        white, _ = read_freesurfer(_read(f"sub-04.{hemi}.white", folder))
        sphere, _ = read_freesurfer(_read(f"sub-04.{hemi}.sphere.reg", folder))
        halves.append((target, sphere, own, pial, white, normals(pial, own)))
        labels.append(np.array([index.get(x, 0) for x in surface.read_annot(_read(f"fsaverage6.{hemi}.annot", folder))]))
        places.append(surface.read_gifti(surface._read("pial_left.gii.gz" if side == "L" else "pial_right.gii.gz", folder))[0])
    light = [openness(h[3], h[5]) for h in halves]  # each half alone, or the inner side is black when the brain opens
    read = np.concatenate([on_sphere(t, s, f, np.c_[p, w, n, a]) for (t, s, f, p, w, n), a in zip(halves, light)])
    points, white, normal, light = read[:, :3], read[:, 3:6], read[:, 6:9], read[:, 9]
    # Turned (never stretched) to the position of the average brain, whose points are the first ones of each half.
    n = len(points) // 2
    average = np.concatenate(places)
    same = points[np.r_[:len(places[0]), n:n + len(places[1])]]
    u, _, v = np.linalg.svd((same - same.mean(0)).T @ (average - average.mean(0)))
    turn = u @ np.diag([1, 1, np.linalg.det(u @ v)]) @ v
    points, white, normal = points @ turn, white @ turn, normal @ turn
    middle = (points.min(0) + points.max(0)) / 2
    return {"points": points - middle, "white": white - middle, "size": float(np.abs(points - middle).max()),
            "normals": normal / np.maximum(np.linalg.norm(normal, axis=1, keepdims=True), 1e-12), "open": np.clip(light, 0, 1), "faces": faces, "labels": labels}


def region_points(folder=DATA_DIR):
    """An exposed spot near the middle of each region: (100, 3), longest side = 1."""
    s = shape(folder)
    label, out = np.concatenate(s["labels"]), []
    for i in range(1, 101):
        own = np.flatnonzero(label == i)
        middle = s["points"][own].mean(0)
        own = own[s["points"][own, 0] * (-1 if i <= 50 else 1) > 0]  # folds near the middle can cross it; the page tells the half by this point
        own = own[s["open"][own] >= np.quantile(s["open"][own], .7)]
        out.append(s["points"][own[np.linalg.norm(s["points"][own] - middle, axis=1).argmin()]] / s["size"])
    return np.array(out)


def brain_bytes(folder=DATA_DIR):
    """Gzip, little-endian, one column after the other: points and triangles per half (2 uint32), size in mm (float32),
    points (int16, longest side = 32767), inner surface minus points (int8, 127 = MM), normals (int8), openness (uint8),
    three regions and their shares per point (uint8), triangles of one half (uint16; the other half uses the same)."""
    s = shape(folder)
    n = len(s["points"]) // 2
    soft = [soft_labels(s["faces"], label) for label in s["labels"]]
    columns = (np.round(s["points"] / s["size"] * 32767).astype("<i2"), np.clip(np.round((s["white"] - s["points"]) / MM * 127), -127, 127).astype("i1"),
               np.round(s["normals"] * 127).astype("i1"), np.round(s["open"] * 255).astype("u1"), np.concatenate([x[0] for x in soft]).astype("u1"),
               np.round(np.concatenate([x[1] for x in soft]) * 255).astype("u1"), s["faces"].astype("<u2"))
    return gzip.compress(struct.pack("<2If", n, len(s["faces"]), s["size"]) + b"".join(np.ascontiguousarray(c.T).tobytes() for c in columns), 9, mtime=0)
