import re
import unittest

import numpy as np

from brain_executor import atlas, cortex, site_build as s, surface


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
    def test_links_are_the_strongest_and_never_the_region_itself(self):
        w = np.array([[9, 1, 3, 0], [1, 9, 2, 0], [3, 2, 9, 0], [0, 0, 0, 9.0]])
        self.assertEqual(s.strongest_links(w, 2), [[2, 1], [2, 0], [0, 1], []])


if __name__ == "__main__":
    unittest.main()
