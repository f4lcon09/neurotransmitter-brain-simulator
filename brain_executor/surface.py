"""Brain surface for the 3D page: fsaverage5 pial mesh with Schaefer 100 labels.

The files are downloaded by `fetch` and never stored in this repository. Labels: CBIG, MIT.
Mesh: made by FreeSurfer and shipped by nilearn, which lists its license as unknown.
It is a FreeSurfer template, so the FreeSurfer license probably applies (docs/handoff/022-answer.md).
It is an average template for display, not a person's brain, and distances must not be
measured on it.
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

from .atlas import CENTROID_COMMIT, CENTROID_FILE, DATA_DIR

MESH = "https://raw.githubusercontent.com/nilearn/nilearn/5fda1b5e3d90f3171f7f99715c1d669d8178708a/nilearn/datasets/data/fsaverage5/"
LABELS = (f"https://raw.githubusercontent.com/ThomasYeoLab/CBIG/{CENTROID_COMMIT}/stable_projects/brain_parcellation/"
          "Schaefer2018_LocalGlobal/Parcellations/FreeSurfer5.3/fsaverage5/label/")
FILES = {
    "pial_left.gii.gz": (MESH, "1e76fe43ac194c15fd272643f7ae7995621e2a496b3102b2d6175f0f8e6d7fc8"),
    "pial_right.gii.gz": (MESH, "fdfae008bc10acf7cba82737ea5db9a7298948c41884a2d3330a785783a60a91"),
    "lh.Schaefer2018_100Parcels_7Networks_order.annot": (LABELS, "b19c45830f473c802db40171d6af745950edccd614d58f1cf5a25d1b2aa6adce"),
    "rh.Schaefer2018_100Parcels_7Networks_order.annot": (LABELS, "49f7fa5960baca9b291557499a125eb242f3dd17001cc41e5d345d69d3f30c86"),
}


def _checked(name, content):
    if hashlib.sha256(content).hexdigest() != FILES[name][1]:
        raise ValueError(f"{name}: content differs from the pinned version")
    return content


def fetch(folder=DATA_DIR):
    folder.mkdir(parents=True, exist_ok=True)
    new = []
    for name, (base, _) in FILES.items():
        if not (folder / name).exists():
            with urllib.request.urlopen(base + name, timeout=60) as r:
                content = _checked(name, r.read())
            (folder / name).write_bytes(content)
            new.append(name)
    return new


def _read(name, folder):
    path = folder / name
    if not path.exists():
        raise FileNotFoundError(f"{path} missing; run: python -m brain_executor fetch")
    return _checked(name, path.read_bytes())


def read_gifti(content):
    """(vertices, triangles) of a gzipped GIFTI surface."""
    arrays = {}
    for a in ElementTree.fromstring(gzip.decompress(content)).iter("DataArray"):
        kind = {"NIFTI_TYPE_FLOAT32": "<f4", "NIFTI_TYPE_INT32": "<i4"}[a.get("DataType")]
        raw = zlib.decompress(base64.b64decode(a.find("Data").text))
        arrays[a.get("Intent")] = np.frombuffer(raw, kind).reshape(int(a.get("Dim0")), int(a.get("Dim1")))
    return arrays["NIFTI_INTENT_POINTSET"], arrays["NIFTI_INTENT_TRIANGLE"]


def read_annot(content):
    """Region name of each vertex, from a FreeSurfer annotation (big-endian)."""
    n, = struct.unpack_from(">i", content)
    pairs = np.frombuffer(content, ">i4", 2 * n, 4).reshape(n, 2)
    at = 4 + 8 * n

    def integers(count):
        nonlocal at
        values = struct.unpack_from(f">{count}i", content, at)
        at += 4 * count
        return values

    def string():
        nonlocal at
        size, = integers(1)
        text = content[at:at + size]
        at += size
        return text.rstrip(b"\0").decode()

    has_table, version, _ = integers(3)
    if has_table != 1 or version != -2:
        raise ValueError("unsupported annotation format")
    string()  # original file name
    names = {}
    for _ in range(integers(1)[0]):
        integers(1)
        name = string()
        r, g, b, _ = integers(4)
        names[r + (g << 8) + (b << 16)] = name
    out = np.empty(n, object)
    out[pairs[:, 0]] = [names.get(int(c), "") for c in pairs[:, 1]]
    return out


@lru_cache
def region_names(folder=DATA_DIR):
    """The 100 names in connectome order (order checked only indirectly, see atlas.distances)."""
    path = folder / CENTROID_FILE[0]
    if not path.exists():
        raise FileNotFoundError(f"{path} missing; run: python -m brain_executor fetch")
    return tuple(line.split(",")[1] for line in path.read_text().splitlines()[1:] if line)


@lru_cache
def mesh(folder=DATA_DIR):
    """(vertices, triangles, region): region 1 to 100 per triangle, 0 = no cortex (medial wall)."""
    index = {name: i for i, name in enumerate(region_names(folder), 1)}
    points, faces, labels, start = [], [], [], 0
    for side, hemi in (("left", "lh"), ("right", "rh")):
        p, f = read_gifti(_read(f"pial_{side}.gii.gz", folder))
        names = read_annot(_read(f"{hemi}.Schaefer2018_100Parcels_7Networks_order.annot", folder))
        points.append(p)
        faces.append(f + start)
        labels.append(np.array([index.get(x, 0) for x in names], np.uint8))
        start += len(p)
    points, faces, corner = np.concatenate(points), np.concatenate(faces), np.concatenate(labels)[np.concatenate(faces)]
    # A triangle on a border takes the label that two of its corners share.
    region = np.where(corner[:, 1] == corner[:, 2], corner[:, 1], corner[:, 0])
    return points, faces, region


def mesh_bytes(folder=DATA_DIR):
    """Little-endian: counts (2 uint32), vertices (float32), triangles (uint16), regions (uint8)."""
    p, f, r = mesh(folder)
    return struct.pack("<2I", len(p), len(f)) + p.astype("<f4").tobytes() + f.astype("<u2").tobytes() + r.astype("u1").tobytes()
