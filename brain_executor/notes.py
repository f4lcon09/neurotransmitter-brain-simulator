"""Notes the person chose to save, in notes/notes.json on this computer (ignored by git).

Nothing is saved automatically: the AI makes mistakes, and a saved mistake would come back
as if it were a fact. Notes are context for the assistant, never a source.
"""
import json
import os
import threading
import uuid
from datetime import datetime
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "notes" / "notes.json"
MAX_TEXT, MAX_QUESTION, MAX_NOTES = 4000, 1000, 300
LOCK = threading.Lock()


class NotesError(Exception):
    """A problem to show to the user, already in PT-BR / EN."""


def load(path=None):
    path = path or PATH
    if not path.exists():
        return []
    try:
        notes = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(notes, list) or not all(isinstance(n[k], str) for n in notes for k in ("id", "date", "question", "text")):
            raise ValueError
    except (ValueError, KeyError, TypeError):
        # Never overwrite a file we cannot read: it may still be recoverable by hand.
        raise NotesError(f"Não consegui ler {path.name}; nada foi alterado. / Could not read {path.name}; nothing changed.") from None
    return notes


def _write(notes, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(notes, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(temporary, path)


def add(text, question="", path=None):
    """Save one note. `question` is filled when the text is an answer of the AI."""
    path = path or PATH
    text, question = text.strip(), question.strip()
    if not text or len(text) > MAX_TEXT or len(question) > MAX_QUESTION:
        raise NotesError(f"A anotação precisa ter de 1 a {MAX_TEXT} letras. / A note needs 1 to {MAX_TEXT} characters.")
    with LOCK:
        notes = load(path)
        if len(notes) >= MAX_NOTES:
            raise NotesError("Limite de anotações atingido; apague alguma. / Too many notes; delete some.")
        notes.append({"id": uuid.uuid4().hex, "date": datetime.now().strftime("%Y-%m-%d %H:%M"), "question": question, "text": text})
        _write(notes, path)
    return notes


def delete(note_id, path=None):
    path = path or PATH
    with LOCK:
        notes = load(path)
        kept = [n for n in notes if n["id"] != note_id]
        if len(kept) != len(notes):
            _write(kept, path)
    return kept
