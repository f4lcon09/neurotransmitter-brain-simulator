import unittest

from brain_executor.params import OPTIONAL, Param, load_scenario, scenario_names


class TestParams(unittest.TestCase):
    def test_every_scenario_loads_with_provenance(self):
        self.assertIn("typical", scenario_names())
        for name in scenario_names():
            for p in load_scenario(name).params.values():
                self.assertTrue(p.source.startswith("https://doi.org/") or p.label == "hypothesis")

    def test_paper_values(self):
        v = load_scenario("typical").values()
        self.assertEqual((v["A"], v["B"], v["C"], v["C2"], v["C3"]), (3.25, 22, 135, 108, 33.75))

    def test_acetylcholine_hypotheses_go_opposite_ways(self):
        base, up, down = (load_scenario(n).values() for n in ("typical", "acetylcholine-2021", "nicotine-2023"))
        self.assertLess(down["alpha"], base["alpha"])
        self.assertGreater(up["alpha"], base["alpha"])
        self.assertGreater(up["beta"], base["beta"])

    def test_nicotine_changes_only_what_its_study_supports(self):
        base, v = load_scenario("typical").values(), load_scenario("nicotine-2023").values()
        self.assertEqual([k for k in v if v[k] != base[k]], ["alpha"])

    def test_every_scenario_says_what_it_is_and_what_it_is_not(self):
        base = load_scenario("typical").values()
        for name in scenario_names():
            s = load_scenario(name)
            for u in s.sources:
                self.assertTrue(u.startswith("https://doi.org/"), name)
            for k, v in s.values().items():
                if base.get(k) != v:  # everything that differs from the paper is labelled as our assumption
                    self.assertTrue(s.params[k].label == "hypothesis" or k == "isp_bound", (name, k))
            if s.group in ("condition", "age"):
                self.assertTrue(s.sources, name)
                self.assertIn("não descreve uma pessoa", s.caveat_pt)
                self.assertIn("suposição nossa", s.caveat_pt)

    def test_no_scenario_uses_the_receptor_map_without_a_source(self):
        for name in scenario_names():
            k = load_scenario(name).params["k_receptor"]
            self.assertTrue(k.value == 0 or k.source, name)

    def test_competing_hypotheses_exist_side_by_side(self):
        up, down = load_scenario("down-inhibition-higher").values(), load_scenario("down-inhibition-lower").values()
        self.assertGreater(up["B"], 22)
        self.assertLess(down["B"], 22)

    def test_typical_has_no_delay_and_no_plasticity(self):
        for name in scenario_names():
            self.assertEqual(bool(set(load_scenario(name).params) & OPTIONAL), name == "rest-experimental", name)

    def test_rejects_unsourced_out_of_range_and_unknown(self):
        for bad in ((1, 0, 2, "full text", ""), (3, 0, 2, "hypothesis", ""), (1, 0, 2, "sure", ""),
                    (float("nan"), 0, 2, "hypothesis", "")):
            with self.assertRaises(ValueError):
                Param(*bad)
        with self.assertRaises(ValueError):
            load_scenario("../typical")
