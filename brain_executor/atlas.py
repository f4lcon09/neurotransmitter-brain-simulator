"""Connectome and receptor maps from Hansen 2022 (Schaefer 100, cortex only), plus
parcel centroids of the Schaefer atlas (CBIG repository, MIT licence) for distances.

Data license: CC BY-NC-SA 4.0. Files are downloaded to a local folder that git
ignores; they are never redistributed here. The commit and the SHA-256 of each
file are pinned, so everyone gets the same bytes.
"""
import hashlib
import io
import urllib.request
from pathlib import Path

import numpy as np

CENTROID_SOURCE = "https://doi.org/10.1093/cercor/bhx179"  # Schaefer 2018, the atlas itself
CENTROID_COMMIT = "10858c07f8c7de85343be5d8b5ab3fac05efaf61"  # ThomasYeoLab/CBIG, MIT licence (LICENSE.md)
CENTROID_PATH = ("stable_projects/brain_parcellation/Schaefer2018_LocalGlobal/Parcellations/MNI/"
                 "Centroid_coordinates/Schaefer2018_100Parcels_7Networks_order_FSLMNI152_1mm.Centroid_RAS.csv")
SOURCE = "https://doi.org/10.1038/s41593-022-01186-3"
COMMIT = "f8b41da92a733f99368c1f39d4959731aa1316c1"
BASE = f"https://raw.githubusercontent.com/netneurolab/hansen_receptors/{COMMIT}/"
FILES = {
    "sc_weighted.npy": ("data/schaefer/sc_weighted.npy", "b111ff2fb6e739dfaa9881d1d0213fb6ce03d916b552cec0a30e0c1c3ed9b8a9"),
    "a4b2.csv": ("data/PET_parcellated/scale100/A4B2_flubatine_hc30_hillmer.csv", "7b5796cbb2277cde66f20370545f0154903320b217704bc2580bca6fcf174e6d"),
}
# Not in FILES because it comes from another repository; handled by fetch_centroids().
CENTROID_FILE = ("centroids.csv", "d2814735c4bb3bcea2d9786b68aac48012a997a8f4856fe56ddff9cc13796a53")
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def fetch(folder=DATA_DIR):
    """Download missing files. Returns the names downloaded now."""
    folder.mkdir(parents=True, exist_ok=True)
    new = []
    for name, (path, _) in FILES.items():
        if not (folder / name).exists():
            with urllib.request.urlopen(BASE + path, timeout=60) as r:
                content = r.read()
            _check(name, content)
            (folder / name).write_bytes(content)
            new.append(name)
    return new


def _check(name, content):
    if hashlib.sha256(content).hexdigest() != FILES[name][1]:
        raise ValueError(f"{name}: content differs from the pinned version")


def _read(name, folder):
    path = folder / name
    if not path.exists():
        raise FileNotFoundError(f"{path} missing; run: python -m brain_executor fetch")
    content = path.read_bytes()
    _check(name, content)
    return io.BytesIO(content)


def connectome(folder=DATA_DIR):
    m = np.load(_read("sc_weighted.npy", folder), allow_pickle=False)
    if m.shape != (100, 100) or not np.allclose(m, m.T) or np.diag(m).any() or (m < 0).any():
        raise ValueError("unexpected connectome")
    return m


def a4b2_z(folder=DATA_DIR):
    """A4B2 nicotinic receptor density, z-scored: relative between regions only."""
    d = np.genfromtxt(_read("a4b2.csv", folder), delimiter=",")
    if d.shape != (100,) or not np.isfinite(d).all():
        raise ValueError("unexpected receptor map")
    return (d - d.mean()) / d.std()


def fetch_centroids(folder=DATA_DIR):
    """Download the Schaefer 100 centroid table (pinned commit, SHA-256). True if downloaded now."""
    name, digest = CENTROID_FILE
    folder.mkdir(parents=True, exist_ok=True)
    if (folder / name).exists():
        return False
    url = f"https://raw.githubusercontent.com/ThomasYeoLab/CBIG/{CENTROID_COMMIT}/{CENTROID_PATH}"
    with urllib.request.urlopen(url, timeout=60) as r:
        content = r.read()
    if hashlib.sha256(content).hexdigest() != digest:
        raise ValueError(f"{name}: content differs from the pinned version")
    (folder / name).write_bytes(content)
    return True


def distances(folder=DATA_DIR):
    """Euclidean distance in mm between parcel centroids (MNI space), shape (100, 100).

    A stand-in for fibre length, which is longer (fibres are curved). Row order is
    assumed to match the connectome (Schaefer 100, 7 networks, left then right
    hemisphere); the check is indirect: distance correlates negatively with
    log connection weight, and homotopic pairs are strong.
    """
    path = folder / CENTROID_FILE[0]
    if not path.exists():
        raise FileNotFoundError(f"{path} missing; run: python -m brain_executor fetch")
    content = path.read_bytes()
    if hashlib.sha256(content).hexdigest() != CENTROID_FILE[1]:
        raise ValueError("centroids: content differs from the pinned version")
    c = np.genfromtxt(io.BytesIO(content), delimiter=",", skip_header=1, usecols=(2, 3, 4))
    if c.shape != (100, 3):
        raise ValueError("unexpected centroid table")
    return np.linalg.norm(c[:, None] - c[None], axis=2)
