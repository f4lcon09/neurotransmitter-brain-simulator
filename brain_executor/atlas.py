"""Connectome and receptor maps from Hansen 2022 (Schaefer 100, cortex only).

Data license: CC BY-NC-SA 4.0. Files are downloaded to a local folder that git
ignores; they are never redistributed here. The commit and the SHA-256 of each
file are pinned, so everyone gets the same bytes.
"""
import hashlib
import io
import urllib.request
from pathlib import Path

import numpy as np

SOURCE = "https://doi.org/10.1038/s41593-022-01186-3"
COMMIT = "f8b41da92a733f99368c1f39d4959731aa1316c1"
BASE = f"https://raw.githubusercontent.com/netneurolab/hansen_receptors/{COMMIT}/"
FILES = {
    "sc_weighted.npy": ("data/schaefer/sc_weighted.npy", "b111ff2fb6e739dfaa9881d1d0213fb6ce03d916b552cec0a30e0c1c3ed9b8a9"),
    "a4b2.csv": ("data/PET_parcellated/scale100/A4B2_flubatine_hc30_hillmer.csv", "7b5796cbb2277cde66f20370545f0154903320b217704bc2580bca6fcf174e6d"),
}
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
