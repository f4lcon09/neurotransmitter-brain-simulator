import unittest

import numpy as np
from scipy.integrate import solve_ivp

from brain_executor.measures import peak_frequency, spectrum
from brain_executor.model import normalize_rows, receptor_gain, simulate
from brain_executor.params import load_scenario

RING = np.roll(np.eye(6), 1, 1) + np.roll(np.eye(6), -1, 1)


def values(**changes):
    return {**load_scenario("typical").values(), **changes}


class TestModel(unittest.TestCase):
    def test_matches_independent_solver(self):
        # Paper equations written again with literal numbers, solved by adaptive Runge-Kutta.
        w = np.array([[0, 0.3, 0.7], [1, 0, 0], [0.5, 0.5, 0]])
        S = lambda u: 5 / (1 + np.exp(0.56 * (6 - u)))

        def rhs(_, s):
            x0, x1, x2, x3, d0, d1, d2, d3 = s.reshape(8, 3)
            f = S(108 * x1 - 33.75 * x2 + 135 * 0.5 * x3)
            return np.concatenate((
                d0, d1, d2, d3,
                325 * f - 200 * d0 - 1e4 * x0,
                325 * (2 + S(135 * x0 - 135 * 0.25 * x2)) - 200 * d1 - 1e4 * x1,
                1100 * S(33.75 * x0) - 100 * d2 - 2500 * x2,
                162.5 * (w @ f) - 100 * d3 - 2500 * x3))

        t = np.arange(0, 0.5, 0.005)
        s = solve_ivp(rhs, (0, 0.5), np.zeros(24), t_eval=t, rtol=1e-9, atol=1e-11).y.reshape(8, 3, -1)
        reference = (108 * s[1] - 33.75 * s[2] + 67.5 * s[3]).T
        error = [np.abs(simulate(values(), w, 0.5, 0, dt=dt, noise=False)[:, 0] - reference).max()
                 for dt in (1e-4, 5e-5)]
        self.assertLess(error[1], 0.02 * np.ptp(reference))
        self.assertAlmostEqual(error[0] / error[1], 2, delta=0.3)  # first-order convergence

    def test_isolated_region_oscillates_near_alpha(self):
        out = simulate(values(alpha=0, beta=0), np.zeros((4, 4)), 30, 5)[:, 0]
        peak = np.median(peak_frequency(*spectrum(out, 200)))
        self.assertTrue(8 <= peak <= 11, peak)

    def test_normalization_gives_every_region_the_same_total_input(self):
        w = np.abs(np.random.default_rng(1).normal(size=(5, 5)))
        np.testing.assert_allclose(normalize_rows(w).sum(1), 1)
        with self.assertRaises(ValueError):
            normalize_rows(np.zeros((2, 2)))

    def test_batch_equals_single_runs_and_seed_repeats(self):
        w = normalize_rows(RING)
        sweep = values(alpha=np.array([[0.2], [0.7]]))
        batch = simulate(sweep, w, 2, 1, seed=3)
        for i, alpha in enumerate((0.2, 0.7)):
            np.testing.assert_allclose(batch[:, i], simulate(values(alpha=alpha), w, 2, 1, seed=3)[:, 0])
        self.assertFalse(np.allclose(batch, simulate(sweep, w, 2, 1, seed=4)))

    def test_noise_amplitude_converges_with_step(self):
        sd = [simulate(values(alpha=0, beta=0), np.zeros((100, 100)), 8, 2, dt=dt)[:, 0].std(0).mean()
              for dt in (5e-4, 2.5e-4)]
        self.assertLess(abs(sd[1] / sd[0] - 1), 0.15, sd)

    def test_receptor_gain(self):
        z = np.array([-1.0, 0.0, 2.0])
        np.testing.assert_array_equal(receptor_gain(0.5, 0, z), [0.5] * 3)
        np.testing.assert_allclose(receptor_gain(0.5, 0.1, z), [0.45, 0.5, 0.6])
        self.assertEqual(receptor_gain(0.5, 5, z)[0], 0)


ISP = dict(rho=2.5, tau=2.0, bound=1.0, c4_min=3.375)


class TestISP(unittest.TestCase):
    def test_isp_off_is_bit_identical_to_v0(self):
        # SHA-256 of the output of the v0 model (commit 1d2bfa1, before ISP existed), same inputs.
        import hashlib
        w = normalize_rows(RING)
        out = simulate(values(alpha=np.array([[0.2], [0.7]])), w, 3, 1, seed=3)
        self.assertEqual(hashlib.sha256(out.tobytes()).hexdigest(),
                         "d1a722961ddfca37e78b96db64714f6eb39f883b55d14378a78c514ccc188d3a")
        np.testing.assert_array_equal(out, simulate(values(alpha=np.array([[0.2], [0.7]])), w, 3, 1, seed=3, isp=None))

    def test_isp_update_follows_the_equation(self):
        # One step from rest: x = 0, so zeta_inh = S(0), zeta_pyr = S(0) with the sigmoid of the model.
        v = values(alpha=0.0, beta=0.0)
        info = {}
        simulate(v, np.zeros((2, 2)), 0.002, 0, dt=1e-3, fs=1000, noise=False, isp=ISP, info=info)
        s0 = 5 / (1 + np.exp(0.56 * 6))
        expect = 33.75 + 1e-3 / 2 * s0 * (s0 - 2.5) * (33.75 - 3.375) / 135
        self.assertAlmostEqual(info["c4_trace"][1, 0], expect, places=12)

    def test_isp_stays_bounded_and_counts_clips(self):
        w = normalize_rows(RING)
        info = {}
        out = simulate(values(), w, 4, 1, seed=1, isp=ISP | {"rho": 0.01, "tau": 0.01}, info=info)
        self.assertTrue(np.isfinite(out).all())
        self.assertGreaterEqual(info["c4_trace"].min(), 3.375)
        self.assertEqual(info["clips"].shape, (1,))

    def test_isp_with_huge_tau_stays_close_to_v0(self):
        w = normalize_rows(RING)
        a = simulate(values(), w, 2, 1, seed=2)
        b = simulate(values(), w, 2, 1, seed=2, isp=ISP | {"tau": 1e9})
        self.assertLess(np.abs(a - b).max(), 1e-3)
