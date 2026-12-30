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


def simulate(values, weights, duration, discard, seed=0, dt=1e-3, fs=200, noise=True, delays=None, isp=None, info=None):
    """Euler-Maruyama integration.

    isp (default None = off, output identical to v0) turns on inhibitory synaptic
    plasticity: C4 becomes a state per region and run, dC4/dt = zeta_inh (zeta_pyr - rho)(C4/C - c4_min/C)^bound / tau. It is a dict
    with rho, tau, bound, c4_min (scalars or arrays broadcastable to (runs, regions))
    and pyr = "full" (default) or "local". If `info` is a dict it is filled with
    diagnostics (mean C4 and mean pyramidal rate per run, from t = 0, at rate fs).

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
    extra = [np.atleast_2d(np.asarray(isp[k], float)).shape for k in ("rho", "tau", "bound", "c4_min")] if isp else []
    shape = np.broadcast_shapes(alpha.shape, beta.shape, r0.shape, (1, n), *extra)
    A, B, a, b, ad = v["A"], v["B"], v["a"], v["b"], v["a_long"]
    C, C1, C2, C3, C4 = v["C"], v["C1"], v["C2"], v["C3"], v["C4"]
    p, sd = v["p_mean"], v["p_sd"]
    if isp is not None:
        C4 = np.full(shape, float(C4))
        rho, tau, bound, c4_min = (np.asarray(isp[k], float) for k in ("rho", "tau", "bound", "c4_min"))
        pyr = isp.get("pyr", "full")
        if pyr not in ("full", "local"):
            raise ValueError("isp pyr must be 'full' or 'local'")
        clips = np.zeros(shape[0], dtype=np.int64)
        c4_trace, rate_trace = [], []

    def rate(potential, slope):
        return v["zeta_max"] / (1 + np.exp(slope * (v["theta"] - potential)))

    def coupled(firing, i):
        buf[i % ring] = firing.T
        if uniform:
            return (weights @ buf[(i - lag[0]) % ring]).T
        # Only existing connections, grouped by target region.
        total = np.zeros((n, shape[0]))
        total[target[first]] = np.add.reduceat(buf[(i - lag) % ring, source] * strength, first, axis=0)
        return total.T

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
        target, source = np.nonzero(np.ones((n, n)) if uniform else weights)
        lag, strength = D[target, source], np.asarray(weights)[target, source][:, None]
        first = np.r_[0, np.flatnonzero(np.diff(target)) + 1]
        ring = lag.max() + 1
        buf = np.zeros((ring, n, shape[0]))
    steps, skip = round((duration + discard) / dt), round(discard / dt)
    out = np.empty(((steps - skip) // every, *shape))
    for i in range(steps):
        local = C2 * x[1] - C4 * x[2]
        potential = local + C * alpha * x[3]
        if i >= skip and (i - skip) % every == 0 and (i - skip) // every < len(out):
            out[(i - skip) // every] = potential
        firing = rate(potential, r0)
        if isp is not None:
            if i % every == 0:
                c4_trace.append(C4.mean(1))
                rate_trace.append(firing.mean(1))
            zeta_inh = rate(C3 * x[0], v["r2"])
            zeta_pyr = firing if pyr == "full" else rate(local, r0)
            C4_old = C4
            C4 = C4_old + dt / tau * zeta_inh * (zeta_pyr - rho) * ((C4_old - c4_min) / C) ** bound
            low = C4 < c4_min
            clips += low.sum(1)
            C4 = np.maximum(C4, c4_min)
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
    if isp is not None:
        if not np.isfinite(C4).all():
            raise FloatingPointError("C4 diverged")
        if info is not None:
            info.update(c4_trace=np.array(c4_trace), rate_trace=np.array(rate_trace),
                        clips=clips, c4_final=C4.mean(1), steps=steps * shape[1])
    return out
