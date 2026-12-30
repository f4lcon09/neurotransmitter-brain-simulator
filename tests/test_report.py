import json
import re
import unittest
from html import unescape

import numpy as np

from brain_executor import report
from brain_executor.measures import summarize
from brain_executor.params import load_scenario


class TestReport(unittest.TestCase):
    def test_uncertain_values_and_disclaimer_are_shown(self):
        s = load_scenario("nicotine-2023")
        v = np.random.default_rng(0).normal(size=(6000, 100)).cumsum(0) * 0.1
        html = report.scenario_report([s], {s.name: [summarize(v, 200) | {"trace": v[:800, ::25]}]})
        self.assertIn("Não é diagnóstico", html)
        self.assertIn("abstract only", html)
        for name in s.uncertain():
            self.assertIn(f"<td>{name}</td>", html)
        for data in re.findall(r'data-d="([^"]*)"', html):
            json.loads(unescape(data))
        self.assertNotIn("nan", html.lower())

    def test_more_than_three_lines_are_refused(self):
        with self.assertRaises(ValueError):
            report.line_chart([0, 1], [("a", [0, 1])] * 4, "x", (0, 1), [], [])
