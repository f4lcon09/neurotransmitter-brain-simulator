"""Rhythms of real people at rest, from the open LEMON EEG (Babayan 2019), to set next to the model.

Young adults only. Measured on open data, not a norm. Scalp electrodes are not cortical
regions: compare the shape of the numbers, never millivolts.
"""
import json
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from scipy import signal

from .measures import BANDS, band_shares, peak_frequency

URL = "https://fcp-indi.s3.amazonaws.com/"
ROOT = "data/Projects/INDI/MPI-LEMON/"
EEG = ROOT + "EEG_MPILMBB_LEMON/EEG_Preprocessed_BIDS_ID/EEG_Preprocessed/"
YOUNG = ("20-25", "25-30", "30-35")
PEOPLE, SEED = 40, 0


def listing():
    """{person: {file name: size}} of the preprocessed EEG in the public bucket."""
    found, token = {}, ""
    while True:
        query = f"?list-type=2&prefix={EEG}" + (f"&continuation-token={urllib.request.quote(token, safe='')}" if token else "")
        with urllib.request.urlopen(URL + query, timeout=60) as r:
            page = r.read().decode()
        for person, name, size in re.findall(r"<Key>[^<]*/(sub-\d{6})/(sub-\d{6}_E[CO]\.(?:set|fdt))</Key>.*?<Size>(\d+)</Size>", page):
            found.setdefault(person, {})[name] = int(size)
        more = re.search(r"<NextContinuationToken>([^<]+)<", page)
        if not more:
            return found
        token = more[1]


def choose(files, table, people=PEOPLE, seed=SEED):
    """Random young adults who have all four files. Drawn before looking at any signal."""
    ages = dict(line.split(",")[0::2] for line in table.splitlines()[1:] if line.count(",") == 2)
    able = sorted(p for p, f in files.items() if len(f) == 4 and ages.get(p) in YOUNG)
    return [able[i] for i in np.random.default_rng(seed).permutation(len(able))[:people]]


def fetch(folder, people=PEOPLE):
    """Downloads what is missing and checks every size. Returns the people chosen."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    files = listing()
    with urllib.request.urlopen(URL + ROOT + "Participants_MPILMBB_LEMON.csv", timeout=60) as r:
        chosen = choose(files, r.read().decode("utf-8-sig"), people)

    def one(job):
        person, name, size = job
        path = folder / name
        if path.exists() and path.stat().st_size == size:
            return
        part = path.with_suffix(path.suffix + ".part")
        urllib.request.urlretrieve(f"{URL}{EEG}{person}/{name}", part)
        if part.stat().st_size != size:
            raise OSError(f"{name}: tamanho errado / wrong size")
        part.replace(path)

    with ThreadPoolExecutor(6) as pool:
        list(pool.map(one, [(p, n, s) for p in chosen for n, s in files[p].items()]))
    (folder / "chosen.json").write_text(json.dumps(chosen), encoding="utf-8")
    return chosen


WINDOW = 4  # seconds: short, because the recordings were cut where they were cleaned


def load(path):
    """(signal of shape (time, electrodes), sampling rate, samples where the recording was cut)."""
    from scipy.io import loadmat
    m = loadmat(path, squeeze_me=True, struct_as_record=False)
    eeg = m["EEG"]
    x = np.fromfile(Path(path).with_suffix(".fdt"), "<f4").reshape(-1, eeg.nbchan).astype(float)
    cuts = sorted(int(e.latency) for e in np.atleast_1d(eeg.event) if str(e.type) == "boundary")
    return x - x.mean(1, keepdims=True), float(eeg.srate), cuts


def joined_spectrum(x, fs, cuts, window=WINDOW):
    """Welch spectrum whose windows never cross a cut, averaged by the number of windows."""
    n = int(window * fs)
    total, count = 0, 0
    for a, b in zip([0, *cuts], [*cuts, len(x)]):
        if b - a >= n:
            f, p = signal.welch(x[a:b], fs=fs, nperseg=n, axis=0)
            k = 1 + (b - a - n) // (n - n // 2)
            total, count = total + k * p, count + k
    return f, total / count, count


def alpha_peak(f, power, low=7, high=14):
    """Hz of the alpha bump over the 1/f background, or None without a clear bump.

    Mean over electrodes, minus a straight line fitted in log-log outside the alpha range.
    """
    p = np.log10(power.mean(1))
    side = ((f >= 2) & (f < low)) | ((f > high) & (f <= 40))
    rest = p - np.polyval(np.polyfit(np.log10(f[side]), p[side], 1), np.log10(np.maximum(f, 0.1)))
    i = np.flatnonzero((f >= low) & (f <= high))
    k = i[rest[i].argmax()]
    return float(f[k]) if k not in (i[0], i[-1]) and rest[k] > 0.1 else None


def person(folder, name):
    out = {}
    for eyes in ("EC", "EO"):
        f, p, windows = joined_spectrum(*load(Path(folder) / f"{name}_{eyes}.set"))
        out[eyes] = band_shares(f, p) | {"alpha_peak_hz": alpha_peak(f, p), "highest_hz": float(np.median(peak_frequency(f, p))), "minutes": windows * WINDOW / 120}
    return out


def group(rows):
    """Median, middle half and middle 90% of the people, per eyes condition and measure."""
    out = {}
    for eyes in ("EC", "EO"):
        out[eyes] = {}
        for m in rows[0][eyes]:
            v = [r[eyes][m] for r in rows if r[eyes][m] is not None]
            out[eyes][m] = {"n": len(v)} | {f"p{q}": round(float(np.percentile(v, q)), 2) for q in (5, 25, 50, 75, 95)}
    return out


def measure(folder, out):
    """Writes the group numbers only (people.json): nothing about any single person."""
    folder = Path(folder)
    rows = [person(folder, n) for n in json.loads((folder / "chosen.json").read_text(encoding="utf-8"))]
    result = {"source": "LEMON, Babayan 2019, https://doi.org/10.1038/sdata.2018.308", "label": "measured on open data (LEMON), not a norm",
              "people": len(rows), "ages": "20-35", "seed": SEED, "window_s": WINDOW, "groups": group(rows)}
    Path(out).mkdir(parents=True, exist_ok=True)
    (Path(out) / "people.json").write_text(json.dumps(result, indent=1), encoding="utf-8")
    return result, rows
