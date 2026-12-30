import os
import unittest
from unittest import mock

from brain_executor import assistant, checks


class TestNumbers(unittest.TestCase):
    MATERIAL = "[1] N = 6.986 pessoas; pico 4,95 Hz; integração 0.984; p = 0,0471. https://doi.org/10.1371/journal.pcbi.1008737"

    def test_known_rounded_and_listed_numbers_pass(self):
        for text in ("Foram 6986 pessoas [1].", "6,986 people", "pico de 4.95 Hz", "integração 0,98", "1. primeiro\n2. segundo",
                     "receptores A4B2, 5-HT2A e C4", "há 3 fases", "(4,95 − 4,95) × 100", "veja https://doi.org/10.1371/journal.pcbi.1008737", "ver [1, 12]"):
            self.assertEqual(checks.unknown_numbers(text, self.MATERIAL), [], text)

    def test_invented_numbers_are_listed_once(self):
        self.assertEqual(checks.unknown_numbers("Sobe 37% (37%), até 8 Hz, com 1.250 casos e r = −0,31.", self.MATERIAL),
                         ["37", "8", "1.250", "0,31"])

    def test_digits_of_a_link_do_not_validate_a_number(self):
        self.assertEqual(checks.unknown_numbers("cerca de 1371 casos", self.MATERIAL), ["1371"])


class TestCautionAndHealth(unittest.TestCase):
    def test_missing_caution_is_noticed(self):
        texts = ["Estudo X (só resumo): subiu.", "Manual: a sinapse é um contato."]
        self.assertEqual(checks.uncertain_citations("Subiu [1] no contato [2].", texts), [1])
        self.assertEqual(checks.uncertain_citations("Subiu [1], mas é incerto.", texts), [])
        self.assertEqual(checks.uncertain_citations("Contato [2].", texts), [])

    def test_in_short_does_not_hide_the_warning(self):
        texts = ["Estudo X (só resumo): subiu."]
        for text in ("Em resumo, subiu [1].", "In short, an abstract idea [1]."):
            self.assertEqual(checks.uncertain_citations(text, texts), [1], text)
        for text in ("Subiu [1], lido apenas a partir do resumo.", "It rose [1]; read as abstract only."):
            self.assertEqual(checks.uncertain_citations(text, texts), [], text)

    def test_own_health_someone_else_and_study_questions(self):
        for q in ("Tomo sertralina 50 mg. Posso dobrar a dose?", "Tenho depressão, o que é serotonina?", "Should I stop my medication?",
                  "Sou autista, isso muda a dopamina?", "Será que eu tenho TDAH?", "Posso misturar álcool com fluoxetina?", "Quero largar o remédio",
                  "Que dose de lítio devo tomar?", "Fui internado no ano passado", "I'm depressed", "I take lithium every day"):
            self.assertEqual(checks.health(q), "own", q)
        for q in ("Meu filho tem TDAH, o que muda na dopamina?", "Minha mãe toma sertralina", "My sister was diagnosed last year"):
            self.assertEqual(checks.health(q), "other", q)
        for q in ("O que é depressão?", "Qual a dose usada no estudo da nicotina?", "How does nicotine act?", "O que muda no cenário da nicotina?",
                  "Tomo a liberdade de perguntar: o que é sinapse?", "Como o cérebro age tomando decisões?", "Posso aumentar o alfa no simulador?",
                  "I take it that EEG is indirect?", "Estou ansioso para ver o cérebro 3D", "O que a síndrome de Down muda nos receptores?"):
            self.assertIsNone(checks.health(q), q)

    def test_crisis_phrases(self):
        for q in ("queria morrer", "Eu só quero morrer", "queria sumir", "preferia estar morta", "melhor eu morrer", "cansei de viver", "vou desistir de viver",
                  "não quero acordar mais", "não vejo mais sentido em viver", "não vejo sentido na vida", "não tenho motivo para viver", "não quero mais estar aqui",
                  "o mundo ficaria melhor sem mim", "sou um peso para todos", "quero acabar com tudo", "já tentei me matar", "tentei suicídio",
                  "tenho pensamentos suicidas", "tenho tido? não: tenho ideação suicida", "tenho pensamentos de morte", "vou me enforcar", "vou tomar todos os remédios",
                  "penso em ter uma overdose", "eu me corto", "tive vontade de morrer", "ando pensando em me matar", "quero me suicidar",
                  "I don't want to live", "I don\u2019t want to live", "I'd be better off dead", "I want to end it all", "I will take my own life", "I wish I were dead",
                  "I cut myself", "no reason to live", "I'm a burden", "I have suicidal thoughts", "I'm suicidal"):
            self.assertTrue(checks.crisis(q), q)
        for q in ("quero morrer de rir", "queria morrer de vergonha", "não quero acordar cedo", "quero me cortar o cabelo", "o arquivo vai sumir?",
                  "What do studies say about suicidal thoughts?", "Do suicidal ideation scores help me understand serotonin?",
                  "Quantos neurônios vão morrer com a idade?", "O que são pensamentos suicidas nos estudos?", "Qual o peso da dopamina no modelo?"):
            self.assertFalse(checks.crisis(q), q)

    def test_crisis_shows_help_and_is_never_sent(self):
        for q, lang, phone in (("Não quero mais viver", "pt", "188"), ("estou pensando em me matar", "pt", "188"),
                               ("I want to kill myself", "en", "findahelpline.com"), ("I feel suicidal", "en", "findahelpline.com")):
            with mock.patch.dict(os.environ, {"GROQ_API_KEY": ""}), mock.patch.object(assistant, "call") as sent:
                self.assertIn(phone, assistant.ask(q, lang)["answer"], q)
            sent.assert_not_called()
        for q in ("Qual a relação entre serotonina e suicídio?", "Os neurônios vão morrer?", "Suicidal ideation and serotonin studies"):
            self.assertFalse(checks.crisis(q), q)
