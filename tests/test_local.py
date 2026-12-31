import unittest

import numpy as np

from brain_executor import atlas, local


class TestLocal(unittest.TestCase):
    @unittest.skipUnless((atlas.DATA_DIR / "centroids.csv").exists(), "run: python -m brain_executor fetch")
    def test_only_the_chosen_network_changes(self):
        inside = local.members()
        self.assertTrue((inside.sum(0) == 1).all())  # every region in one network
        for name, key in (("gaba-lower", "B"), ("glutamate-higher", "A"), ("noradrenaline-lower", "r0")):
            v = local.changed(name, inside)
            rest = local.changed(local.CONTROL, np.zeros_like(inside))
            self.assertTrue((np.asarray(v[key])[~inside] == np.broadcast_to(rest[key], inside.shape)[~inside]).all())
            self.assertTrue((np.asarray(v[key])[inside] != np.broadcast_to(rest[key], inside.shape)[inside]).all())

    def test_a_region_counts_only_when_every_repetition_agrees(self):
        rest = {"peak_hz": np.full((3, 3), 9.0), "sd_mv": np.full((3, 3), 8.0)}
        runs = {"peak_hz": np.array([[8.5, 8.5, 8.9]] * 2 + [[8.5, 9.1, 8.9]]), "sd_mv": np.full((3, 3), 8.0)}
        self.assertEqual(local.moved(runs, rest)["peak_hz"].tolist(), [-1, 0, 0])  # all agree; one does not; too small


if __name__ == "__main__":
    unittest.main()
