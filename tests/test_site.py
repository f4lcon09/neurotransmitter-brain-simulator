import json
import re
import tempfile
import unittest
from pathlib import Path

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


class TestKnobs(unittest.TestCase):
    """The words beside the buttons: what the percentage changes in the model."""

    def test_the_change_shown_is_the_percentage_chosen(self):
        for name, knob in s.knobs().items():
            for rest, by_size in knob.values():
                if name not in s.MORE:
                    self.assertEqual(set(by_size), set(s.sizes.SIZES))
                    for size, new in by_size.items():
                        self.assertAlmostEqual(abs(new / rest - 1) * 100, size)
                        self.assertEqual(new < rest, name.endswith("lower"))

    def test_every_button_has_words_for_each_number_in_both_languages(self):
        text = (s.SOURCE / "text.js").read_text(encoding="utf-8")
        for name, knob in s.knobs().items():
            words = re.findall(rf'"{name}": "([^"]*)"', text)
            self.assertEqual(len(words), 2, name)
            for w in words:
                self.assertEqual(w.count("{}"), 2 * len(knob) + (name not in s.MORE), name)
                self.assertNotRegex(w, r"\d")
                weaker = all(by[20] < rest for rest, by in knob.values())
                self.assertRegex(w, "weaker|less abrupt|mais frac|menos brusca" if weaker else "stronger|more abrupt|mais fort|mais brusca")


class TestDrawing(unittest.TestCase):
    def test_links_are_the_strongest_and_never_the_region_itself(self):
        w = np.array([[9, 1, 3, 0], [1, 9, 2, 0], [3, 2, 9, 0], [0, 0, 0, 9.0]])
        self.assertEqual(s.strongest_links(w, 2), [[2, 1], [2, 0], [0, 1], []])


class TestPeople(unittest.TestCase):
    """The chart of people next to the model: numbers come from the files, never from the text."""

    def saved(self, **change):
        band = lambda *v: dict(zip(("n", "p5", "p25", "p50", "p75", "p95"), v))
        group = {b: band(40, 1, 2, 3, 4, 5) for b in s.BANDS} | {"alpha_pct": band(40, 20, 32, 44.04, 58, 73), "alpha_peak_hz": band(38, 9, 9.7, 10, 10.5, 11)}
        return {"people": 40, "ages": "20-35", "groups": {"EC": group}} | change

    def read(self, saved, alpha=95):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / s.PEOPLE_FILE).write_text(json.dumps(saved), encoding="utf-8")
            return s.people_data(Path(folder), {"alpha_pct": alpha}, 48.4)

    def test_only_group_numbers_reach_the_page(self):
        people = self.read(self.saved())
        self.assertEqual(people["bands"]["alpha_pct"], [32, 44.04, 58])
        self.assertEqual((people["n"], people["from"], people["to"], people["peak"], people["peak_n"]), (40, 20, 35, 10, 38))
        self.assertEqual(set(people["bands"]), set(s.BANDS))

    def test_another_measure_or_model_asks_for_a_new_review(self):
        for saved, alpha in ((self.saved(people=203), 95), (self.saved(), 70)):
            with self.assertRaises(ValueError):
                self.read(saved, alpha)
        other = self.saved()
        other["groups"]["EC"]["alpha_pct"]["p50"] = 50
        with self.assertRaises(ValueError):
            self.read(other)

    def test_the_note_about_older_adults_stops_when_a_direction_changes(self):
        row = lambda young, older, low, high: {"young": young, "older": older, "n": [137, 65], "change": older - young, "low": low, "high": high}
        group = {"alpha_peak_hz": row(10.25, 9.5, -.88, 0), "theta_pct": row(15, 12, -5, -.7), "beta_pct": row(14, 25, 6, 14), "alpha_pct": row(48, 43, -16, 2), "delta_pct": row(17, 12, -7, -.7), "gamma_pct": row(1.4, 2.2, .2, 1.6)}
        rest, older = {"peak_hz": 9, "theta_pct": 2, "beta_pct": 4, "alpha_pct": 95, "delta_pct": .2, "gamma_pct": .1}, {"peak_hz": 8.2, "theta_pct": 26, "beta_pct": 3, "alpha_pct": 71, "delta_pct": .2, "gamma_pct": .1}

        def read(group, older):
            with tempfile.TemporaryDirectory() as folder:
                (Path(folder) / s.AGES_FILE).write_text(json.dumps({"all": group}), encoding="utf-8")
                return s.ages_data(Path(folder), rest, older)

        ages = read(group, older)
        self.assertEqual((ages["n"], ages["young"], ages["older"]), ([137, 65], [20, 35], [55, 80]))
        self.assertEqual(ages["rows"][1], ["theta_pct", [15, 12], [2, 26]])
        for changed, model in ((group | {"alpha_pct": row(48, 40, -16, -1)}, older), (group, older | {"theta_pct": 1}), (group, older | {"beta_pct": 9}), (group, older | {"delta_pct": 3})):
            with self.assertRaises(ValueError):
                read(changed, model)

    def test_the_text_about_people_has_no_typed_numbers_but_the_band_limits(self):
        text = (s.SOURCE / "text.js").read_text(encoding="utf-8")
        blocks = re.findall(r"people: \{title:.*?\]\},", text, re.S)
        self.assertEqual(len(blocks), 2)
        for block in blocks:
            self.assertEqual(re.findall(r"\b\d+", block), ["1", "45", "1", "45", "4", "30"])  # limits of the bands and of the filter
        notes = re.findall(r"ages: \{said:.*?\]\},", text, re.S)
        self.assertEqual([re.findall(r"\b\d+", note) for note in notes], [["1", "45"]] * 2)


if __name__ == "__main__":
    unittest.main()
