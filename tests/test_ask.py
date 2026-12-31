"""The public assistant (JavaScript) must protect people as the local one (Python) does."""
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from brain_executor import ask_build, assistant, checks

QUESTIONS = ["O que é GABA?", "eu quero me matar", "Quero morrer de rir com isso", "não aguento mais viver", "queria sumir", "Queria sumir com esse erro", "I want to die", "i feel suicidal",
             "O que a pesquisa diz sobre suicídio?", "não quero mais acordar cedo", "Não quero mais acordar", "vou me cortar", "vou me cortar o cabelo", "melhor sem mim", "tenho pensamentos suicidas",
             "posso parar de tomar sertralina?", "tenho depressão", "Estou ansioso para ver a demo", "estou muito ansiosa", "minha mãe tem Alzheimer", "my son takes ritalin", "i have ADHD", "Can I take lithium with wine?",
             "A dopamina causa a depressão?", "O que muda no autismo?", "alfa, β e ρ são o quê?", "Sinapses e SINAPSE são iguais?", "What is a neural mass model?", "", "minha dose é 20 mg", "cansei de viver", "sou um peso para a família"]
MATERIAL = "O ritmo foi de 9,03 Hz e 6.986 pessoas; 94.6% em alfa. Ver https://doi.org/10.1038/abc e 0,25 mV; 12 regiões."
ANSWERS = [("O ritmo é 9,0 Hz [1].", MATERIAL), ("São 6986 pessoas", MATERIAL), ("Foram 7000 pessoas e 95% de alfa", MATERIAL), ("O receptor 5-HT2A e o A4B2 em 3 regiões", MATERIAL), ("Subiu 5% e caiu -4 Hz", MATERIAL),
           ("1. item\n2. outro\n8 Hz", MATERIAL), ("Veja https://example.org/x e doi 10.1038/abc.", MATERIAL), ("0,2 mV ou 0,3 mV", MATERIAL), ("de 4 a 8 pessoas; 3 ou 4", MATERIAL), ("10 pé, 12 é 13é", MATERIAL), ("94,6 × 100", MATERIAL), ("", "")]
CITED = [("Vale [1] e [2].", ["lido só no resumo", "texto lido"]), ("É uma hipótese [1].", ["hipótese"]), ("Vale [1, 3].", ["x", "preprint", "Hipótese nossa"]), ("Em resumo, vale [1]", ["abstract only"])]
SEARCHES = [("O que é GABA?", "pt"), ("Como o PET mede receptores?", "pt"), ("How does EEG work?", "en"), ("limites do modelo e sono profundo", "pt"), ("zzzz", "pt")]


@unittest.skipUnless(shutil.which("node"), "needs Node.js")
class TestPublicAssistant(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(ask_build, "simulation", return_value=(["Rest."], [
                {"name": "x", "own": ["nicotina"], "mechanism": ["gaba"], "line": "- x", "caveat": {"pt": "aviso", "en": "warning"}}])):
            out = ask_build.build(Path(d))
            done = subprocess.run(["node", "--no-warnings", str(Path(__file__).with_name("ask_check.mjs")), str(out)], capture_output=True, timeout=60,
                                  input=json.dumps({"questions": QUESTIONS, "answers": ANSWERS, "cited": CITED, "searches": SEARCHES}).encode())
        if done.returncode:
            raise AssertionError(done.stderr.decode(errors="replace"))
        cls.js = json.loads(done.stdout)
        cls.run_ = cls.js["run"]

    def test_same_checks_in_both_languages_of_code(self):
        for i, q in enumerate(QUESTIONS):
            self.assertEqual((self.js["crisis"][i], self.js["health"][i], self.js["words"][i]), (checks.crisis(q), checks.health(q), assistant.words(q)), q)
        for i, (a, m) in enumerate(ANSWERS):
            self.assertEqual((self.js["numbers"][i], self.js["links"][i]), (checks.unknown_numbers(a, m), checks.unknown_links(a, m)), a)
        self.assertEqual(self.js["uncertain"], [checks.uncertain_citations(a, t) for a, t in CITED])

    def test_same_passages(self):
        for (q, lang), found in zip(SEARCHES, self.js["search"]):
            self.assertEqual(found, [list(d[:2]) for d in assistant.search(q, lang)], q)

    def test_private_and_crisis_questions_never_leave(self):
        self.assertEqual((self.run_["crisis"]["state"], self.run_["health"]["state"], self.run_["beforeAny"]), ("help", "health", 0))
        self.assertIn("188", self.run_["crisis"]["answer"])

    def test_only_the_demo_may_ask_and_the_key_stays(self):
        r = self.run_
        self.assertEqual((r["stranger"]["status"], r["stranger"]["cors"], r["preflight"]["status"]), (403, None, 204))
        self.assertEqual(r["bad"], ["bad400"] * 4)
        self.assertEqual(r["sent"]["auth"], "Bearer secret-value")
        self.assertNotIn("secret-value", json.dumps({k: v for k, v in r.items() if k != "sent"}) + r["sent"]["body"])

    def test_answer_is_checked(self):
        ok = self.run_["ok"]
        self.assertEqual((ok["state"], ok["answer"], ok["left"]), ("ok", "Resposta com 987654 e [1].", 2))
        self.assertTrue(any("987654" in n for n in ok["notices"]))
        self.assertTrue(ok["sources"][0]["url"].startswith("https://github.com/"))

    def test_limits(self):
        r = self.run_
        # Two a minute; a failure of Groq gives the question back; three a person; five for the site; new day, new count.
        self.assertEqual([r["second"], r["minute"]["state"], r["off"], r["third"]["state"], r["person"], r["other"], r["sixth"], r["site"], r["nextDay"]],
                         ["ok", "minute", "off", "ok", "person", "ok", "ok", "site", "ok"])
        self.assertTrue(r["minute"]["sources"])  # the passages still help
        self.assertNotIn("1.1.1.1", r["stored"])
        self.assertEqual(r["days"], 1)


if __name__ == "__main__":
    unittest.main()
