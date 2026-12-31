import tempfile
import unittest
from pathlib import Path

from brain_executor import assistant as a
from brain_executor import checks, notes


class TestNotes(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "notes" / "notes.json"

    def test_save_read_and_delete(self):
        notes.add("sinapse é contato", path=self.path)
        saved = notes.add("resposta", "pergunta?", self.path)
        self.assertEqual([n["text"] for n in notes.load(self.path)], ["sinapse é contato", "resposta"])
        notes.delete(saved[0]["id"], self.path)
        notes.delete("unknown", self.path)
        self.assertEqual([n["question"] for n in notes.load(self.path)], ["pergunta?"])

    def test_limits_and_unreadable_file(self):
        for text in ("  ", "x" * (notes.MAX_TEXT + 1)):
            with self.assertRaises(notes.NotesError):
                notes.add(text, path=self.path)
        self.path.parent.mkdir(exist_ok=True)
        self.path.write_text("{broken", encoding="utf-8")
        with self.assertRaises(notes.NotesError):
            notes.add("nova", path=self.path)
        self.assertEqual(self.path.read_text(encoding="utf-8"), "{broken")

    def test_folder_is_ignored_by_git(self):
        self.assertIn("notes/", (a.ROOT / ".gitignore").read_text(encoding="utf-8").split())


class TestMemory(unittest.TestCase):
    NOTES = [{"id": "1", "date": "d", "question": "", "text": "A ocitocina me interessa. https://doi.org/10.1/meu"},
             {"id": "2", "date": "d", "question": "O que é EEG?", "text": "EEG mede tensão."}]

    def test_only_matching_notes_are_sent_and_are_not_a_source(self):
        used = a.pick_notes("O que é ocitocina?", self.NOTES)
        self.assertEqual([n["id"] for n in used], ["1"])
        text = a.build_messages("O que é ocitocina?", notes=used)[-1]["content"]
        self.assertNotIn("EEG mede", text)
        self.assertEqual(checks.unknown_links("https://doi.org/10.1/meu", text.partition(a.END)[0]), ["https://doi.org/10.1/meu"])

    def test_crisis_note_is_never_sent(self):
        note = {"id": "3", "date": "d", "question": "", "text": "Não quero mais viver, a ocitocina não ajuda."}
        self.assertEqual([n["id"] for n in a.pick_notes("O que é ocitocina?", [note, *self.NOTES])], ["1"])

    def test_follow_up_uses_the_previous_question(self):
        def hits(question, word, previous):
            return sum(word in text.lower() for *_, text in a.search(question, previous=previous))
        for question in ("E isso foi medido em pessoas?", "E ela foi medida como?"):
            self.assertGreater(hits(question, "autis", "O que é o autismo?"), hits(question, "autis", ""))
        # A change of subject wins over the previous question.
        self.assertIn("massa neural", a.search("O que é uma massa neural?", previous="O que é o autismo?")[0][1].lower())

    def test_longest_request_fits_the_plan(self):
        long = [{"id": "", "date": "2026-12-30 10:00", "question": "ocitocina " * 90, "text": "ocitocina " * 390}] * 3
        history = [("p" * 1000, "r" * 4000)] * 9
        messages = a.build_messages("O que é ocitocina? " * 50, notes=a.pick_notes("ocitocina", long), history=history)
        self.assertEqual([m["role"] for m in messages], ["system"] + ["user", "assistant"] * a.TURNS + ["user"])
        self.assertLess(sum(len(m["content"]) for m in messages) / 3 + a.MAX_ANSWER, 8000)
