"""Prepares one brain for the prototype. Usage: python design/prototipo/montar.py DOWNLOADS NAME OUT

NAME is `media` (fsaverage) or a folder with one person's FreeSurfer surfaces. The person's surface
is read at the points of the fsaverage sphere, through sphere.reg, so region labels and triangles
are the ones of fsaverage6 and are never redrawn by hand. Drawing only.
"""
import base64
import gzip
import struct
import sys
import zlib
from pathlib import Path
from xml.etree import ElementTree

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.spatial import cKDTree

sys.path.insert(0, str(Path(__file__).parents[2]))
from brain_executor import surface  # noqa: E402

N6 = 40962


def gifti(path):
    out = {}
    for a in ElementTree.parse(path).getroot().iter("DataArray"):
        raw = base64.b64decode(a.find("Data").text)
        raw = zlib.decompress(raw) if "GZip" in a.get("Encoding") else raw
        kind = {"NIFTI_TYPE_FLOAT32": "<f4", "NIFTI_TYPE_INT32": "<i4"}[a.get("DataType")]
        out[a.get("Intent")] = np.frombuffer(raw, kind).reshape(int(a.get("Dim0")), -1)
    return out["NIFTI_INTENT_POINTSET"].astype(float), out["NIFTI_INTENT_TRIANGLE"]


def freesurfer(path):
    b = path.read_bytes()
    at = b.index(b"\n\n", 3) + 2
    n, f = np.frombuffer(b, ">i4", 2, at)
    return np.frombuffer(b, ">f4", 3 * n, at + 8).reshape(-1, 3).astype(float), np.frombuffer(b, ">i4", 3 * f, at + 8 + 12 * n).reshape(-1, 3).astype(int)


def onto_sphere(target, sphere, faces, values):
    """Barycentric reading of `values` (one per source vertex) at the target points of the sphere."""
    unit = lambda x: x / np.linalg.norm(x, axis=1, keepdims=True)
    target, sphere = unit(target), unit(sphere)
    near = cKDTree(sphere[faces].mean(1)).query(target, k=24, workers=-1)[1]
    best, weight, face = np.full(len(target), -9.0), np.zeros((len(target), 3)), np.zeros(len(target), int)
    for k in range(near.shape[1]):
        f = near[:, k]
        a, b, c = (sphere[faces[f, j]] for j in range(3))
        w = np.stack([np.einsum("ij,ij->i", target, np.cross(x, y)) for x, y in ((b, c), (c, a), (a, b))], 1)
        w /= np.where(np.abs(w.sum(1)) < 1e-15, 1, w.sum(1))[:, None]
        better = w.min(1) > best
        best[better], weight[better], face[better] = w.min(1)[better], w[better], f[better]
    weight = np.clip(weight, 0, None)
    weight /= weight.sum(1, keepdims=True)
    return np.einsum("ij,ijk->ik", weight, values[faces[face]]), (best < -.05).mean()


def normals(p, f):
    n, c = np.zeros_like(p), np.cross(p[f[:, 1]] - p[f[:, 0]], p[f[:, 2]] - p[f[:, 0]])
    for j in range(3):
        for k in range(3):
            n[:, k] += np.bincount(f[:, j], c[:, k], len(p))
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)


def openness(p, n, count=110, cell=1.0):
    """How much sky each point sees, 0 to 1, from depth maps in many directions."""
    seen, total = np.zeros(len(p)), np.zeros(len(p))
    for i in range(count):
        z = 1 - (2 * i + 1) / count
        t = i * np.pi * (3 - 5 ** .5)
        d = np.array([np.cos(t) * (1 - z * z) ** .5, np.sin(t) * (1 - z * z) ** .5, z])
        u = np.cross(d, [0, 0, 1] if abs(z) < .9 else [1, 0, 0])
        u /= np.linalg.norm(u)
        x, y, h = np.round(p @ u / cell).astype(int), np.round(p @ np.cross(d, u) / cell).astype(int), p @ d
        x, y = x - x.min() + 1, y - y.min() + 1
        grid = np.full((x.max() + 2, y.max() + 2), -1e9)
        np.maximum.at(grid, (x, y), h)
        facing = np.clip(n @ d, 0, None)
        top = np.mean([grid[x + a, y + b] for a in (0, 1) for b in (0, 1)], 0)
        seen += facing * np.clip(1 - (top - h - 1.5) / 3, 0, 1)
        total += facing
    return seen / np.maximum(total, 1e-9)


def neighbors(f, n):
    e = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]])
    a = coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (n, n)).tocsr()
    a = ((a + a.T) > 0).astype(float)
    return diags(1 / a.sum(1).A1 if hasattr(a.sum(1), "A1") else 1 / np.asarray(a.sum(1)).ravel()) @ a


def main(folder, name, out):
    index = {n: i for i, n in enumerate(surface.region_names(), 1)}
    P, W, N, A, L, Q = [], [], [], [], [], []
    for side, hemi in (("L", "lh"), ("R", "rh")):
        average, f7 = gifti(folder / f"tpl-fsaverage_hemi-{side}_den-164k_pial.surf.gii")
        white, _ = gifti(folder / f"tpl-fsaverage_hemi-{side}_den-164k_white.surf.gii")
        _, f6 = gifti(folder / f"tpl-fsaverage_hemi-{side}_den-41k_pial.surf.gii")
        pial = average
        if name != "media":
            target, _ = gifti(folder / f"tpl-fsaverage_hemi-{side}_den-164k_sphere.surf.gii")
            sphere, faces = freesurfer(folder / name / f"{hemi}.sphere.reg")
            both = np.concatenate([freesurfer(folder / name / f"{hemi}.{k}")[0] for k in ("pial", "white")], 1)
            both, bad = onto_sphere(target, sphere, faces, both)
            pial, white = both[:, :3], both[:, 3:]
            print(name, hemi, "pontos fora do triangulo:", bad)
        label = np.array([index.get(x, 0) for x in surface.read_annot((folder / f"fsaverage6.{hemi}.annot").read_bytes())])
        P.append(pial), W.append(white), N.append(normals(pial, f7)), Q.append(average), L.append(label)
    n7 = len(P[0])
    p, w, n, q = (np.concatenate(x) for x in (P, W, N, Q))
    if name != "media":  # turn only: same position as the average brain, never stretched
        u, _, v = np.linalg.svd((p - p.mean(0)).T @ (q - q.mean(0)))
        r = u @ np.diag([1, 1, np.linalg.det(u @ v)]) @ v
        w, p, n = (w - p.mean(0)) @ r, (p - p.mean(0)) @ r, n @ r
    a = openness(p, n)
    keep = np.r_[:N6, n7:n7 + N6]
    p, w, n, a = p[keep], w[keep], n[keep], a[keep]
    middle = (p.min(0) + p.max(0)) / 2
    size = np.abs(p - middle).max()
    walk = neighbors(f6, N6)
    regions, weights = [], []
    for label in L:
        s = np.eye(101, dtype=np.float32)[label]
        for _ in range(8):
            s = .5 * s + .5 * (walk @ s)
        k = np.argsort(-s, 1, kind="stable")[:, :3]
        x = np.take_along_axis(s, k, 1)
        regions.append(k), weights.append(x / x.sum(1, keepdims=True))
        print(hemi, "rotulo mudado pela borda suave:", (k[:, 0] != label).mean().round(4), "regioes:", len(set(k[:, 0])))
    d = np.clip(np.round((w - p) / 8 * 127), -127, 127)
    planar = lambda x: np.ascontiguousarray(x.T).tobytes()
    blob = b"".join((struct.pack("<2If", N6, len(f6), size), planar(np.round((p - middle) / size * 32767).astype("<i2")), planar(d.astype("i1")),
                     planar(np.round(n * 127).astype("i1")), np.round(a * 255).astype("u1").tobytes(), planar(np.concatenate(regions).astype("u1")),
                     planar(np.round(np.concatenate(weights) * 255).astype("u1")), planar(f6.astype("<u2"))))
    # .gz read by the page itself: static hosts do not compress unknown extensions
    (out / f"{name}.bin.gz").write_bytes(gzip.compress(blob, 9, mtime=0))
    print(name, "mm:", round(size, 1), "bytes:", len(blob), "gz:", (out / f"{name}.bin.gz").stat().st_size)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]))
