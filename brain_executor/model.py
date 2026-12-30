"""Jansen-Rit neural masses coupled by a connectome.

Written from the equations of Coronel-Oliveros 2021
(https://doi.org/10.1371/journal.pcbi.1008737), not from the authors' code.
Time in seconds, potentials in mV.

alpha scales input arriving from other regions, beta scales inhibition onto the
excitatory interneurons, r0 is the slope of the pyramidal sigmoid.
"""
import numpy as np

NOISE_REF_DT = 1e-3  # step at which p_sd is defined in the paper (1 ms)


def normalize_rows(weights):
    """Equation 4 of the paper: the total input to each region sums to 1."""
    total = weights.sum(axis=1, keepdims=True)
    if (total <= 0).any():
        raise ValueError("a region has no incoming connection")
    return weights / total


def receptor_gain(base, k, z):
    """base * (1 + k * z). HYPOTHESIS of this project; k = 0 is homogeneous."""
    return np.maximum(base * (1 + k * np.asarray(z)), 0.0)


def delay_steps(delay_s, dt):
    """Whole simulation steps for delays in seconds (scalar or matrix)."""
    return np.rint(np.asarray(delay_s, float) / dt).astype(int)


def simulate(values, weights, duration, discard, seed=0, dt=1e-3, fs=200, noise=True, delays=None):
    """Euler-Maruyama integration.

    alpha, beta and r0 may be scalars or arrays broadcastable to (runs, regions),
    so a sweep runs as one batch. All runs of a batch share the same noise.
    `weights` must already be normalized. Returns v with shape
    (time, runs, regions), the mean pyramidal potential of each region.

    `delays` (OPTIONAL, default None = instantaneous coupling, bit-identical to v0):
    conduction delays in whole steps, a scalar (same for every pair) or an (n, n)
    integer matrix d_ij. The long-range input to region i becomes
    sum_j w_ij * zeta_j(t - d_ij). A ring buffer of max(d)+1 steps keeps memory
    bounded; the history before t = 0 is taken as zero firing (transient is discarded).
    """
    v = values
    n = len(weights)
    every = round(1 / (fs * dt))
    if every < 1 or abs(every * fs * dt - 1) > 1e-9:
        raise ValueError("1/fs must be a multiple of dt")
    alpha, beta, r0 = (np.atleast_2d(np.asarray(v[k], float)) for k in ("alpha", "beta", "r0"))
    shape = np.broadcast_shapes(alpha.shape, beta.shape, r0.shape, (1, n))
    A, B, a, b, ad = v["A"], v["B"], v["a"], v["b"], v["a_long"]
    C, C1, C2, C3, C4 = v["C"], v["C1"], v["C2"], v["C3"], v["C4"]
    p, sd = v["p_mean"], v["p_sd"]

    def rate(potential, slope):
        return v["zeta_max"] / (1 + np.exp(slope * (v["theta"] - potential)))

    def coupled(firing, i):
        buf[i % ring] = firing
        if uniform:
            return buf[(i - D[0, 0]) % ring] @ weights.T
        delayed = buf[(i - D) % ring, :, cols]  # (n, n, runs): [target, source, run]
        return np.einsum("ij,ijr->ri", weights, delayed)

    rng = np.random.default_rng(seed)
    x = np.zeros((4, *shape))  # pyramidal, excitatory, inhibitory, long-range
    y = np.zeros((4, *shape))  # their derivatives
    # White noise: its increment grows with sqrt(dt), so halving the step does not
    # weaken it. At dt = 1 ms this equals adding N(0, p_sd) to p at every step.
    kick = A * a * sd * np.sqrt(NOISE_REF_DT * dt) if noise else 0.0
    if delays is not None:
        D = np.broadcast_to(np.asarray(delays), (n, n)).astype(int)
        if (D < 0).any():
            raise ValueError("delays must be >= 0")
        uniform = (D == D[0, 0]).all()
        ring = D.max() + 1
        buf = np.zeros((ring, *shape))
        cols = np.arange(n)[None, :]
    steps, skip = round((duration + discard) / dt), round(discard / dt)
    out = np.empty(((steps - skip) // every, *shape))
    for i in range(steps):
        potential = C2 * x[1] - C4 * x[2] + C * alpha * x[3]
        if i >= skip and (i - skip) % every == 0 and (i - skip) // every < len(out):
            out[(i - skip) // every] = potential
        firing = rate(potential, r0)
        dy = np.stack((
            A * a * firing - 2 * a * y[0] - a * a * x[0],
            A * a * (p + rate(C1 * x[0] - C * beta * x[2], v["r1"])) - 2 * a * y[1] - a * a * x[1],
            B * b * rate(C3 * x[0], v["r2"]) - 2 * b * y[2] - b * b * x[2],
            A * ad * (coupled(firing, i) if delays is not None else firing @ weights.T) - 2 * ad * y[3] - ad * ad * x[3],
        ))
        x += dt * y
        y += dt * dy
        if noise:
            y[1] += kick * rng.standard_normal(n)
    if not np.isfinite(out).all():
        raise FloatingPointError("simulation diverged; use a smaller step")
    return out
