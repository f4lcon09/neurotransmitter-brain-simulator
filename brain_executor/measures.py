"""Measures on simulated signals of shape (time, regions)."""
import numpy as np
from scipy import signal


def spectrum(v, fs, window=20):
    """Welch power spectrum, 20 s windows with 50% overlap as in the paper."""
    nperseg = min(int(window * fs), len(v))
    return signal.welch(v - v.mean(0), fs=fs, nperseg=nperseg, axis=0)


def peak_frequency(f, power):
    """Frequency of maximum power above 1 Hz, per region."""
    m = f > 1
    return f[m][power[m].argmax(axis=0)]


BANDS = {"delta_pct": (1, 4), "theta_pct": (4, 8), "alpha_pct": (8, 13), "beta_pct": (13, 30), "gamma_pct": (30, 45)}


def band_shares(f, power):
    """Percent of the 1 to 45 Hz power in each band, median over regions.

    Relative power, peaks and background together. The band limits are our choice.
    """
    total = power[(f >= 1) & (f < 45)].sum(axis=0)
    return {name: float(np.median(100 * power[(f >= low) & (f < high)].sum(axis=0) / total)) for name, (low, high) in BANDS.items()}


def aperiodic_slope(f, power, peak, low=2, high=40, width=1.5):
    """Log-log slope per region, leaving out the peak and its harmonics.

    A comparable output only. It is NOT evidence of excitation/inhibition balance
    (https://doi.org/10.1038/s42003-025-09315-x). The fit range is our choice.
    """
    slopes = []
    for i, pk in enumerate(peak):
        harmonics = pk * np.arange(1, int(high / pk) + 2)
        keep = (f >= low) & (f <= high)
        keep &= np.abs(f[:, None] - harmonics).min(axis=1) > width
        usable = keep.sum() >= 10 and (power[keep, i] > 0).all()
        slopes.append(np.polyfit(np.log10(f[keep]), np.log10(power[keep, i]), 1)[0] if usable else np.nan)
    return np.array(slopes)


def phases(v, fs, center):
    """Instantaneous phase in the band center +/- 3 Hz (3rd order Bessel)."""
    center = max(center, 3.5)
    b, a = signal.bessel(3, [center - 3, center + 3], btype="bandpass", fs=fs)
    return np.angle(signal.hilbert(signal.filtfilt(b, a, v - v.mean(0), axis=0), axis=0))


def integration(ph):
    """Mean Kuramoto order parameter, equation 10 of the paper (0 to 1)."""
    return float(np.abs(np.exp(1j * ph).mean(axis=1)).mean())


def metastability(ph):
    """Standard deviation over time of the Kuramoto order parameter.

    Near 0 = the network sits in one state (fully locked or fully free). Larger =
    it moves between more and less synchronized states. Our choice of a simple
    index; it is not a calibrated value and has no published target here.
    """
    return float(np.abs(np.exp(1j * ph).mean(axis=1)).std())


def _pair_mean(z):
    w = np.abs(z.T @ z.conj()) / len(z)
    n = len(w)
    return float((w.sum() - np.trace(w)) / (n * (n - 1)))


def pair_locking(ph, shifts=10):
    """(mean phase-locking value over pairs, same after breaking the pairing).

    Each pair counts as locked when its phase difference stays constant, whatever the
    difference is. The Kuramoto order parameter only sees phases that are EQUAL, so
    locked phases that cancel out look the same as no synchrony there.

    The control shifts each region in time by its own random amount. It keeps every
    region's rhythm and removes the pairing. Only the excess over it suggests locking.
    Two very regular rhythms stay locked even when shifted, so the control is then
    high and a small excess does NOT prove that regions are independent.
    """
    z = np.exp(1j * ph)
    n, regions = z.shape
    rng = np.random.default_rng(0)
    control = [_pair_mean(np.stack([np.roll(z[:, i], s) for i, s in enumerate(rng.integers(n // 10, n - n // 10, regions))], 1))
               for _ in range(shifts)]
    return _pair_mean(z), float(np.mean(control))


def segregation(ph):
    """Modularity of the best two-way split of the phase-locking matrix.

    Our simplification (leading eigenvector), not the paper's Louvain on BOLD.
    Near 0 = no separate groups. Do not compare the number with the paper's Q.
    """
    z = np.exp(1j * ph)
    w = np.abs(z.T @ z.conj()) / len(z)
    np.fill_diagonal(w, 0)
    k, total = w.sum(0), w.sum()
    m = w - np.outer(k, k) / total
    side = np.where(np.linalg.eigh(m)[1][:, -1] >= 0, 1, -1)
    return float(max(side @ m @ side / (2 * total), 0))


def regional(v, fs):
    """Per region: oscillation size, peak rhythm and mean phase locking with the other regions."""
    peak = peak_frequency(*spectrum(v, fs))
    z = np.exp(1j * phases(v, fs, peak.mean()))
    w = np.abs(z.T @ z.conj()) / len(z)
    return {"sd_mv": v.std(axis=0), "peak_hz": peak, "locking": (w.sum(0) - np.diag(w)) / (len(w) - 1)}


def summarize(v, fs):
    f, power = spectrum(v, fs)
    peak = peak_frequency(f, power)
    slopes = aperiodic_slope(f, power, peak)
    ph = phases(v, fs, peak.mean())
    locking, control = pair_locking(ph)
    return {
        "f": f, "power": power,
        "peak_hz": float(np.median(peak)),
        "sd_mv": float(np.median(v.std(axis=0))),
        "aperiodic_slope": float(np.nanmedian(slopes)) if np.isfinite(slopes).any() else float("nan"),
        "integration": integration(ph),
        "metastability": metastability(ph),
        "pair_locking": locking,
        "pair_control": control,
        "segregation": segregation(ph),
    } | band_shares(f, power)
