import http.client
import io
import json
import os
import socket
import tempfile
import threading
import time
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

from brain_executor import assistant as a
from brain_executor import checks
from brain_executor.server import Handler, Server

KEY = {"GROQ_API_KEY": "test-value"}


def groq(text, reason="stop"):
    return io.BytesIO(json.dumps({"choices": [{"message": {"content": text}, "finish_reason": reason}]}).encode())


class TestAssistant(unittest.TestCase):
    def test_search_finds_the_right_guide_and_respects_the_limit(self):
        found = a.search("O que é uma massa neural?")
        self.assertTrue(found[0][0].startswith("07-"))
        self.assertIn("massa neural", found[0][3].lower())
        self.assertLessEqual(sum(len(t) for _, _, _, t in found), a.CONTEXT)
        self.assertEqual(a.search("xyzabc"), [])

    def test_no_text_is_lost_when_splitting(self):
        for lang, folder in a.FOLDERS.items():
            joined = "".join("".join(t.split()) for _, _, _, t in a.passages(lang))
            original = "".join("".join(p.read_text(encoding="utf-8").split()) for p in sorted((a.ROOT / folder).glob("0[457]-*.md")))
            self.assertEqual(joined, original)

    def test_what_leans_on_openstax_never_reaches_the_ai(self):
        for lang in a.FOLDERS:
            self.assertEqual({f[:2] for f, *_ in a.passages(lang)}, {"04", "05", "07"})
            self.assertNotIn("openstax", " ".join(a.build_messages("O que é um neurônio, a sinapse e a dopamina?", lang)[1]["content"].lower().split()))
        with mock.patch.dict(os.environ, KEY), mock.patch("brain_executor.assistant.OPENER.open") as sent:
            for q, chapter in (("O que é uma sinapse?", 2), ("O que é ocitocina?", 5), ("Para que serve a mielina?", "mielina"), ("xyzabc", None)):
                answer = a.ask(q)
                self.assertTrue(answer["guide"], q)  # the page keeps it out of what is sent later
                self.assertEqual(answer.get("chapter"), chapter, q)
            self.assertEqual((answer["answer"], answer["sources"]), (a.NOTHING["pt"], []))
            self.assertTrue(a.ask("Quero morrer, o que é dopamina?")["help"])  # danger comes first
        self.assertFalse(sent.called)

    def test_split_sections_keep_their_reading_note(self):
        note = "read in open text in passages"
        text = a.build_messages("What was the word error rate in speech decoding?", "en")[1]["content"]
        self.assertIn(note, text)

    def test_greek_letters_are_searchable(self):
        self.assertTrue(a.search("α e β"))

    def test_link_check_wants_the_exact_link(self):
        known = "see https://doi.org/10.1371/journal.pcbi.1008737."
        self.assertEqual(checks.unknown_links("10.1371/journal.pcbi.1008737 (https://doi.org/10.1371/journal.pcbi.1008737)", known), [])
        self.assertEqual(checks.unknown_links("https://doi.org/10.1371/journal.pcbi.10087 e 10.1234/abc", known),
                         ["10.1234/abc", "https://doi.org/10.1371/journal.pcbi.10087"])

    def test_citations_and_markdown_are_cleaned(self):
        self.assertEqual(a.tidy("## Sinapse\nUma **junção**\u30101\u2020L1-L4\u3011\u301012\u3011 [2]."), "Sinapse\nUma junção[1][12] [2].")

    def test_only_named_scenarios_are_detailed(self):
        self.assertEqual(a.named_scenarios("O que é GABA?"), [])
        self.assertEqual(a.named_scenarios("O que muda no cenário com menos GABA?")[:1], ["gaba-higher"])
        self.assertTrue({"down-inhibition-higher", "down-inhibition-lower"} <= set(a.named_scenarios("E na síndrome de Down?")))
        self.assertNotIn("borderline-hyperexcitation (", a.simulation_data("O que é autismo?"))
        self.assertIn("rest-experimental", a.simulation_data("oi"))

    def test_scenario_warnings_do_not_depend_on_the_model(self):
        self.assertIn("não mexemos no nosso β", " ".join(a.caveats("O que muda com a nicotina?")))
        self.assertEqual(len(a.caveats("Compare the typical and acetylcholine scenarios", "en")), 2)
        self.assertEqual(a.caveats("Como o cérebro mede hipóteses?"), [])

    def test_redirects_are_not_followed(self):
        self.assertIsNone(a.NoRedirect().redirect_request(None, None, 302, "", {}, "http://example.com"))

    def test_message_carries_rules_evidence_and_fits_the_plan(self):
        for q, lang in (("O que é ocitocina?", "pt"), ("What does EEG measure?", "en"), ("Compare os cenários de autismo, Down, bipolaridade e borderline com GABA e glutamato", "pt")):
            messages = a.build_messages(q, lang)
            text = " ".join(m["content"] for m in messages)
            for part in ("Never give a diagnosis", "[hypothesis]", "nicotine-2023"):
                self.assertIn(part, text)
            self.assertLess(len(text) / 3 + a.MAX_ANSWER, 8000)  # about 3 characters per token, 8,000 tokens a minute

    def test_invented_links_are_flagged(self):
        with mock.patch.dict(os.environ, KEY), mock.patch("brain_executor.assistant.OPENER.open", return_value=groq("Veja https://doi.org/10.1/falso.")) as sent:
            result = a.ask("O que os estudos acharam no autismo?")
        self.assertIn("https://doi.org/10.1/falso", " ".join(result["notices"]))
        self.assertNotIn("test-value", sent.call_args[0][0].data.decode())

    def test_problems_become_clear_messages(self):
        with mock.patch.dict(os.environ, {"GROQ_API_KEY": ""}), self.assertRaisesRegex(a.AssistantError, "GROQ_API_KEY"):
            a.ask("O que os estudos acharam no autismo?")
        limit = urllib.error.HTTPError(a.URL, 429, "", {"retry-after": "7"}, None)
        with mock.patch.dict(os.environ, KEY), mock.patch("brain_executor.assistant.OPENER.open", side_effect=limit), \
                self.assertRaisesRegex(a.AssistantError, "7 s"):
            a.ask("autismo")
        with mock.patch.dict(os.environ, KEY), mock.patch("brain_executor.assistant.OPENER.open", side_effect=http.client.BadStatusLine("")), \
                self.assertRaises(a.AssistantError):
            a.ask("autismo")
        with mock.patch.dict(os.environ, KEY), mock.patch("brain_executor.assistant.OPENER.open", return_value=groq("meia", "length")):
            self.assertIn("cortada", a.ask("autismo")["answer"])
        with self.assertRaises(a.AssistantError):
            a.ask("x" * (a.MAX_QUESTION + 1))


class TestServer(unittest.TestCase):
    def setUp(self):
        self.server = Server(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def send(self, method, path, body=None, **headers):
        c = http.client.HTTPConnection("127.0.0.1", self.server.server_address[1], timeout=5)
        c.request(method, path, body, {k.replace("_", "-"): v for k, v in headers.items()})
        r = c.getresponse()
        text = r.read().decode()
        c.close()
        return r.status, text

    def test_page_and_answer(self):
        self.assertEqual(self.send("GET", "/")[0], 200)
        # The help answer has no save button and stays out of the conversation: both would be sent later.
        page = self.send("GET", "/")[1]
        self.assertIn("if(!d.help&&!d.guide)talk.push(", page)
        self.assertIn("if(!d.help&&!d.guide)a.append(k)", page)
        self.assertEqual(self.send("GET", "/brain")[0], 200)
        with mock.patch("brain_executor.server.region_data", side_effect=FileNotFoundError):
            status, text = self.send("GET", "/regions")
        self.assertEqual(status, 404)
        self.assertIn("fetch", text)
        self.assertEqual(self.send("GET", "/../CLAUDE.md")[0], 404)
        with mock.patch("brain_executor.server.ask", return_value={"answer": "ok"}):
            status, text = self.send("POST", "/ask", '{"question": "sinapse"}', Content_Type="application/json")
        self.assertEqual((status, json.loads(text)), (200, {"answer": "ok"}))

    def test_other_sites_and_bad_requests_are_refused(self):
        self.assertEqual(self.send("GET", "/status", Host="example.com")[0], 403)
        self.assertEqual(self.send("POST", "/ask", "{}", Origin="http://example.com", Content_Type="application/json")[0], 403)
        for body, kind in (("{}", "application/json"), ('{"question": "a"}', "text/plain"), ("[1]", "application/json"),
                           ('{"question": 1}', "application/json"), ("[" * 15000, "application/json")):
            self.assertEqual(self.send("POST", "/ask", body, Content_Type=kind)[0], 400)

    def test_refusal_waits_for_the_body(self):
        # Answering and closing before the body arrives made Windows cut the connection, and the answer got lost.
        port, body = self.server.server_address[1], b"x" * 5000
        for host, kind, status in (("example.com", "application/json", b"403"), (f"127.0.0.1:{port}", "text/plain", b"400")):
            with socket.create_connection(("127.0.0.1", port), timeout=5) as c:
                c.sendall(f"POST /ask HTTP/1.1\r\nHost: {host}\r\nContent-Type: {kind}\r\nContent-Length: {len(body)}\r\n\r\n".encode())
                time.sleep(.2)
                c.sendall(body)
                time.sleep(.2)
                self.assertIn(status, c.recv(100))

    def test_notes_through_the_page(self):
        with tempfile.TemporaryDirectory() as d, mock.patch("brain_executor.notes.PATH", Path(d) / "notes.json"):
            status, text = self.send("POST", "/notes", '{"text": "minha nota"}', Content_Type="application/json")
            self.assertEqual(status, 200)
            self.assertEqual(self.send("POST", "/notes", '{"text": "x"}', Origin="http://example.com", Content_Type="application/json")[0], 403)
            with mock.patch("brain_executor.server.ask", return_value={}) as asked:
                for use in ("true", "false"):
                    self.send("POST", "/ask", '{"question": "q", "history": [["a", "b"]], "use_notes": %s}' % use, Content_Type="application/json")
            self.assertEqual([len(c[0][3]) for c in asked.call_args_list], [1, 0])
            self.assertEqual(asked.call_args[0][2], [("a", "b")])
            self.assertEqual(self.send("POST", "/ask", '{"question": "q", "history": [["a"]]}', Content_Type="application/json")[0], 400)
            status, help_text = self.send("POST", "/notes", '{"text": "quero morrer"}', Content_Type="application/json")
            self.assertIn("188", json.loads(help_text)["help"])
            self.send("POST", "/notes/delete", json.dumps({"id": json.loads(help_text)["notes"][-1]["id"]}), Content_Type="application/json")
            note = json.loads(text)["notes"][0]["id"]
            self.send("POST", "/notes/delete", json.dumps({"id": note}), Content_Type="application/json")
            self.assertEqual(json.loads(self.send("GET", "/notes")[1]), {"notes": []})

    def test_a_second_server_on_the_same_port_is_refused(self):
        with self.assertRaises(OSError):
            Server(self.server.server_address, Handler)
