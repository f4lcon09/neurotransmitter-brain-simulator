import unittest

import numpy as np

from brain_executor import atlas, report, run


@unittest.skipUnless((atlas.DATA_DIR / "centroids.csv").exists(), "run: python -m brain_executor fetch")
class TestRun(unittest.TestCase):
    def test_change_is_carried_to_the_other_base(self):
        v = run.scenario_values("gaba-lower", "rest-experimental")
        self.assertAlmostEqual(v["B"], 22 * 0.8)
        self.assertEqual((v["alpha"], v["isp_rho"]), (0.9, 3.5))
        self.assertEqual(run.scenario_values("acetylcholine-2021", "rest-experimental")["alpha"], 1.0)
        self.assertNotIn("isp_rho", run.scenario_values("gaba-lower"))

    def test_options_only_for_the_experimental_scenario(self):
        self.assertEqual(run.options(run.scenario_values("typical")), {})
        extra = run.options(run.scenario_values("rest-experimental"))
        self.assertEqual(extra["delays"].shape, (100, 100))
        self.assertEqual(extra["isp"]["rho"], 3.5)

    def test_equal_scenarios_run_once(self):
        results = run.run_scenarios(["gaba-lower", "autism-gaba-lower", "typical"], duration=20, discard=2, seeds=1)
        self.assertIs(results["gaba-lower"], results["autism-gaba-lower"])
        self.assertIsNot(results["gaba-lower"], results["typical"])

    def test_marks_need_separated_repetitions(self):
        a = [dict.fromkeys(report.COMPARED, x) for x in (1.0, 1.2)]
        self.assertEqual(report.changed([dict.fromkeys(report.COMPARED, x) for x in (1.1, 1.5)], a), [])
        self.assertEqual(len(report.changed([dict.fromkeys(report.COMPARED, x) for x in (1.3, 1.5)], a)), len(report.COMPARED))
