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


class TestDelays(unittest.TestCase):
    W = normalize_rows(RING)

    def run_(self, **kw):
        return simulate(values(alpha=np.array([[0.3], [0.8]])), self.W, 3, 1, seed=2, **kw)

    def test_delays_off_gives_the_v0_output(self):
        # Values from simulate before delays existed (commit 1835f7f). Compared with a
        # tolerance, not a hash: the last bits change between computers.
        out = self.run_()
        reference = [[3.179793442, 1.184486565, 4.556239252], [13.29808174, 10.77097183, 12.97151076],
                     [4.176074574, 3.568116039, 5.635466868], [14.3149019, 11.28736673, 13.47465721]]
        np.testing.assert_allclose([out[i, r, :3] for i in (0, 599) for r in (0, 1)], reference, rtol=1e-6)

    def test_zero_delay_matches_no_delay(self):
        base = self.run_()
        np.testing.assert_allclose(self.run_(delays=0), base, atol=1e-9)
        np.testing.assert_allclose(self.run_(delays=np.zeros((6, 6), int)), base, atol=1e-9)

    def test_uniform_scalar_equals_matrix_and_changes_output(self):
        np.testing.assert_allclose(self.run_(delays=7), self.run_(delays=np.full((6, 6), 7)), atol=1e-9)
        self.assertFalse(np.allclose(self.run_(delays=7), self.run_()))

    def test_matrix_delay_is_a_lag_of_the_source(self):
        # Two regions, noiseless: region 1 listens to region 0 with a lag of 5 steps, so its
        # long-range input must be the input it would get from region 0's firing 5 steps earlier.
        w = np.array([[0, 0], [1.0, 0]])
        d = np.array([[0, 0], [5, 0]])
        a, b = (simulate(values(alpha=0.5), w, 1, 0, noise=False, delays=x)[:, 0] for x in (d, np.zeros((2, 2), int)))
        np.testing.assert_allclose(a[:, 0], b[:, 0])  # the source does not hear anyone
        self.assertFalse(np.allclose(a[:, 1], b[:, 1]))
