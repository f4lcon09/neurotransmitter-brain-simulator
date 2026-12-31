import json
import tempfile
import unittest
from pathlib import Path

from brain_executor import assistant, eeg_check as e
from brain_executor.params import LABELS, load_scenario, scenario_names

REST = {m: [10.0, 10.1, 10.2] for m in (*e.METRICS, "sd_mv")}


def moved(**changes):
    return {m: [x + changes.get(m, 0) for x in v] for m, v in REST.items()}


class TestEegCheck(unittest.TestCase):
    def test_every_scenario_about_people_has_an_entry_with_provenance(self):
        wanted = {n for n in scenario_names() if load_scenario(n).group in ("condition", "age", "substance", "state")}
        self.assertEqual(set(e.EXPECTED), wanted)
        for name, entry in e.EXPECTED.items():
            self.assertIn(entry["read"], LABELS)
            self.assertTrue(set(entry["checks"]) <= set(e.METRICS) and set(entry["checks"].values()) <= set(e.WANTED), name)
            self.assertTrue(entry["sources"] or not entry["checks"], name)
            self.assertTrue(all(u.startswith(("https://doi.org/", "https://pmc.ncbi.nlm.nih.gov/articles/")) for u in entry["sources"]))

    def test_verdicts(self):
        status = lambda name, **c: e.verdict(name, moved(**c), REST)["status"]
        self.assertEqual(status("autism-gaba-lower", alpha_pct=-3, gamma_pct=2), "agrees")
        self.assertEqual(status("autism-gaba-lower", alpha_pct=-3), "partly")
        self.assertEqual(status("autism-gaba-lower", alpha_pct=3, gamma_pct=-2), "disagrees")
        self.assertEqual(status("nicotine-2023", peak_hz=-1, theta_pct=2, beta_pct=2), "disagrees")  # more against than in favor
        self.assertEqual(status("older-adults", peak_hz=-1, theta_pct=24), "disagrees")  # what the model does; the page says so
        self.assertEqual(status("bipolar-glutamate-higher", delta_pct=5), "unclear")
        self.assertIsNone(e.verdict("gaba-lower", REST, REST))

    def test_small_or_overlapping_changes_do_not_count(self):
        small = e.verdict("autism-gaba-lower", moved(alpha_pct=-0.9, gamma_pct=0.5), REST)
        self.assertEqual([i["result"] for i in small["items"]], ["none", "none"])
        wide = moved() | {"alpha_pct": [1.0, 2.0, 10.05]}
        self.assertEqual(e.verdict("autism-gaba-lower", wide, REST)["items"][0]["result"], "none")

    def test_words_carry_the_numbers(self):
        v = e.verdict("older-adults", moved(peak_hz=-1), REST)
        self.assertIn("de 10,1 Hz para 9,1 Hz (na mesma direção)", e.describe("older-adults", v))
        self.assertIn("Isso não valida o cenário", e.describe("older-adults", e.verdict("older-adults", moved(peak_hz=-1, theta_pct=-2, beta_pct=2), REST)))
        self.assertIn("from 10.1 Hz to 9.1 Hz (same direction)", e.describe("older-adults", v, "en"))

    def test_saved_verdicts_reach_the_assistant_and_expire(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(e.saved(folder), {})
            runs = lambda r: [{m: r[m][i] for m in r} for i in range(3)]
            data = e.record({e.BASE: runs(REST), "older-adults": runs(moved(peak_hz=-1, theta_pct=-2, beta_pct=2)), "gaba-lower": runs(REST)}, 3, 60)
            path = Path(folder) / e.FILE
            path.write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual({n: v["status"] for n, v in e.saved(folder).items()}, {"older-adults": "agrees"})
            self.assertIn("Concorda", assistant.caveats("E no cenário das pessoas idosas?", folder=folder)[0])
            self.assertIn("does not validate", assistant.simulation_data("E no cenário das pessoas idosas?", folder))
            data["scenarios"]["older-adults"]["values"]["B"] += 1  # the scenario changed after the run
            path.write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual(e.saved(folder), {})


if __name__ == "__main__":
    unittest.main()
