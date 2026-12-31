import unittest

import numpy as np

from brain_executor import lemon


def noise(seconds, fs, seed, power=1.0):
    """Background with power falling as 1/f**power."""
    rng = np.random.default_rng(seed)
    n = int(seconds * fs)
    f = np.fft.rfftfreq(n, 1 / fs)
    shape = np.r_[0, f[1:] ** (-power / 2)]
    return np.fft.irfft(np.fft.rfft(rng.standard_normal((n, 4)), axis=0) * shape[:, None], n, axis=0)


class LemonTest(unittest.TestCase):
    def test_choice_is_fixed_young_and_complete(self):
        files = {f"sub-{i:06d}": dict.fromkeys("abcd", 1) for i in range(20)}
        files["sub-000003"] = {"a": 1}
        table = "ID,G,Age\n" + "\n".join(f"sub-{i:06d},1,{'20-25' if i < 10 else '65-70'}" for i in range(20))
        first = lemon.choose(files, table, 5)
        self.assertEqual(first, lemon.choose(files, table, 5))
        self.assertEqual(len(set(lemon.choose(files, table, 40))), 9)
        self.assertNotIn("sub-000003", lemon.choose(files, table, 40))

    def test_windows_do_not_cross_cuts(self):
        x = np.random.default_rng(0).standard_normal((250 * 30, 2))
        cuts = [250 * 10, 250 * 13]
        clean = lemon.joined_spectrum(x, 250, cuts)
        self.assertEqual(clean[2], 4 + 0 + 7)
        x[cuts[0]:cuts[1]] += 1e6  # a piece shorter than a window must not reach the result
        np.testing.assert_allclose(lemon.joined_spectrum(x, 250, cuts)[1], clean[1])

    def test_alpha_peak_is_found_over_the_background_and_absent_without_it(self):
        t = np.arange(120 * 250) / 250
        back = noise(120, 250, 1)
        f, p, _ = lemon.joined_spectrum(back, 250, [])
        self.assertIsNone(lemon.alpha_peak(f, p))
        wave = 2 * back.std() * np.sin(2 * np.pi * 10.25 * t)[:, None]
        f, p, _ = lemon.joined_spectrum(back + wave, 250, [])
        self.assertAlmostEqual(lemon.alpha_peak(f, p), 10.25, delta=0.25)

    def test_group_reports_no_single_person(self):
        rows = [{e: {"alpha_pct": float(i), "alpha_peak_hz": None if i == 0 else 10.0} for e in ("EC", "EO")} for i in range(11)]
        g = lemon.group(rows)["EC"]
        self.assertEqual((g["alpha_pct"]["p50"], g["alpha_pct"]["n"], g["alpha_peak_hz"]["n"]), (5.0, 11, 10))

    def test_age_difference_has_the_right_sign_and_finds_nothing_in_equal_groups(self):
        rng = np.random.default_rng(3)
        young, older = rng.normal(10, 1, 120), rng.normal(9, 1, 70)
        d = lemon.difference([*young, None], older)
        self.assertEqual(d["n"], [120, 70])
        self.assertLess(d["high"], 0)
        self.assertLess(d["older_above_pct"], 40)
        same = lemon.difference(young, young)
        self.assertEqual((same["change"], same["older_above_pct"]), (0, 50))
        self.assertTrue(same["low"] < 0 < same["high"])


if __name__ == "__main__":
    unittest.main()
