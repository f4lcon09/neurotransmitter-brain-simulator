import unittest

import numpy as np

from brain_executor import measures as m

FS = 200
T = np.arange(0, 60, 1 / FS)


class TestMeasures(unittest.TestCase):
    def test_peak(self):
        v = np.stack([np.sin(2 * np.pi * h * T) for h in (6, 10)], 1)
        np.testing.assert_allclose(m.peak_frequency(*m.spectrum(v, FS)), [6, 10], atol=0.1)

    def test_aperiodic_slope_recovers_known_exponent(self):
        f = np.arange(0.05, 100, 0.05)
        power = (f**-2.0 + 0.5 * np.exp(-((f - 8) ** 2) / 0.1))[:, None]
        self.assertAlmostEqual(m.aperiodic_slope(f, power, np.array([8.0]))[0], -2, places=2)

    def test_integration_and_segregation_extremes(self):
        rng = np.random.default_rng(0)
        one = np.repeat(np.cumsum(rng.normal(0.2, 0.3, (4000, 1)), 0), 8, 1)
        two = one.copy()
        two[:, 4:] = np.cumsum(rng.normal(0.2, 0.3, (4000, 1)), 0)
        self.assertGreater(m.integration(one), 0.99)
        self.assertLess(m.integration(rng.uniform(-np.pi, np.pi, (4000, 100))), 0.15)
        self.assertLess(m.segregation(one), 0.01)
        self.assertGreater(m.segregation(two), 0.3)

    def test_pair_locking_sees_phases_that_cancel_out(self):
        rng = np.random.default_rng(0)
        common = np.cumsum(rng.normal(0.2, 0.3, (12000, 1)), 0)
        locking, control = m.pair_locking(common + 2 * np.pi * np.arange(20) / 20)
        self.assertLess(m.integration(common + 2 * np.pi * np.arange(20) / 20), 0.01)
        self.assertGreater(locking, 0.99)
        self.assertLess(control, 0.2)
        locking, control = m.pair_locking(np.cumsum(rng.normal(0.2, 0.3, (12000, 20)), 0))
        self.assertAlmostEqual(locking, control, delta=0.02)
