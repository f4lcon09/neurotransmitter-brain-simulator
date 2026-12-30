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


def simulate(values, weights, duration, discard, seed=0, dt=1e-3, fs=200, noise=True, isp=None, info=None):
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

    rng = np.random.default_rng(seed)
    x = np.zeros((4, *shape))  # pyramidal, excitatory, inhibitory, long-range
    y = np.zeros((4, *shape))  # their derivatives
    # White noise: its increment grows with sqrt(dt), so halving the step does not
    # weaken it. At dt = 1 ms this equals adding N(0, p_sd) to p at every step.
    kick = A * a * sd * np.sqrt(NOISE_REF_DT * dt) if noise else 0.0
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
            A * ad * (firing @ weights.T) - 2 * ad * y[3] - ad * ad * x[3],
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
