import re
import unittest

import numpy as np

from brain_executor import atlas, site_build as s, surface


class TestText(unittest.TestCase):
    text = (s.SOURCE / "text.js").read_text(encoding="utf-8")

    def test_every_region_has_words_in_both_languages(self):
        if not (atlas.DATA_DIR / "centroids.csv").exists():
            self.skipTest("run: python -m brain_executor fetch")
        for half in self.text.split("\nen: {"):
            nets, areas = (re.search(k + r": \{([^}]*)\}", half)[1] for k in ("nets", "areas"))
            for name in surface.region_names():
                _, _, net, *area, _ = name.split("_")
                self.assertRegex(nets, rf"\b{net}: ")
                if area:
                    self.assertRegex(areas, rf"\b{'_'.join(area)}: ")

    def test_both_languages_have_the_same_keys(self):
        pt, en = (set(re.findall(r"(?:[{,]|^ +)\s*(\w+): [\"\[{]", half, re.M)) for half in self.text.split("\npt: {")[1].split("\nen: {"))
        self.assertEqual(pt ^ en, set())


class TestDrawing(unittest.TestCase):
    def test_soft_borders_keep_the_region_inside(self):
        faces = np.array([[i, i + 1, i + 2] for i in range(20)])
        label = np.array([1] * 11 + [2] * 11)
        regions, weights = s.smooth_borders(faces, label, rounds=2)
        self.assertEqual((regions[0, 0], regions[-1, 0]), (1, 2))
        np.testing.assert_allclose(weights.sum(1), 1, atol=1e-6)

    def test_links_are_the_strongest_and_never_the_region_itself(self):
        w = np.array([[9, 1, 3, 0], [1, 9, 2, 0], [3, 2, 9, 0], [0, 0, 0, 9.0]])
        self.assertEqual(s.strongest_links(w, 2), [[2, 1], [2, 0], [0, 1], []])

    @unittest.skipUnless((atlas.DATA_DIR / "pial_left.gii.gz").exists(), "run: python -m brain_executor fetch")
    def test_region_points_sit_on_the_right_side(self):
        points = s.region_points()
        side = np.array([-1 if "_LH_" in n else 1 for n in surface.region_names()])
        self.assertTrue((points[:, 0] * side > 0).all())
        self.assertLessEqual(np.abs(points).max(), 1)


if __name__ == "__main__":
    unittest.main()
