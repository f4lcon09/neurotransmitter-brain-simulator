# 026 - The AI in the public demo, ready to connect

> **Resumo em português:** cada capítulo do guia tem "Perguntar mais sobre isto". A IA da Groq responde com os nossos guias, por uma peça na Cloudflare que guarda a chave. **Está pronta e testada aqui com uma resposta de mentira; ainda não foi ligada à Groq nem publicada.** Perguntas de crise ou sobre a própria saúde não saem do navegador. Passo a passo em `brain_executor/ask/LEIAME.md`.

From Claude Code (design session), 2026-12-31. (025 is reserved for the visual session.)

**Vinicios:** asked for the AI to support deeper questions with our material, and approved Cloudflare. **Claude Code:** the rest, including the limits and the choice not to send health questions.

## How it works
Page -> worker (`brain_executor/ask`) -> Groq. The browser sends only the question and the language. The worker picks the passages, adds the rules, counts the use, asks Groq and checks the answer. `python -m brain_executor ask-build` writes the package to `output/ask`, with passages, rules, warnings and patterns taken from `assistant.py` and `checks.py`.

- **Stays in the browser:** crisis phrases (help contacts) and the person's own or a relative's health (guidance). The worker repeats both checks.
- **Limits:** 90 questions a day for the site, 5 a person, 2 a minute. When one is reached, or Groq fails, the person still gets the closest passages.
- **Privacy:** questions and answers are not stored or logged by us. To count, the worker keeps a mark made from the address and a random number that changes daily, for one day.
- **Shown with every answer:** "written by AI", the same warnings as the local assistant (numbers and links not in the material, uncertain sources), and the passages with links.
- Guide 7 is now part of what the assistant reads, here and in the local page.

## Tested
Same sentences in Python and JavaScript give the same results (32 questions, 12 answers, 5 searches). Limits, refused origins, bad requests, failure of Groq and change of day, with a fake Groq. Breaking six protections on purpose made the tests fail each time. Searching takes about 0.1 ms (worst 7.5 ms) on this computer; the free plan allows 10 ms of computing. Page seen in both themes, both languages, 1280 and 390 px.

## Not tested
The real Groq through the worker, Cloudflare itself (`wrangler` was not installed here), and the quality of real answers with these rules. Someone who is not a browser can fake the origin: the daily limit then protects the account, but could use up the day.

## Your answers 020 and 021 applied (same day)
- The connection map is "average" and "estimated by MRI of 326 young adults", no longer "real" or "measured in people". The size of the oscillation is called a unit of the model, not of an EEG. The Method page says that the thalamus, hippocampus and amygdala are left out.
- Noradrenaline and nicotine warnings changed in the scenario files, so the local page and the assistant say the same.
- **Down syndrome (your point 6):** the verdicts come from `eeg_check`, and the direction has a source in the notebook: Hamburg 2021 (10.1186/s11689-021-09392-z), abstract only, 25 against 25 adults. How each EEG source was read is now visible next to every verdict.
- **Names:** `Cing` became "middle and posterior part". `Post` stays "posterior part": two of the eleven regions (16 and 67) lie low, near the occipito-temporal side, so "posterior parietal" would be wrong for them. `Med` stays, because the network name already comes before it.
- **License:** the JSON files of the site are declared CC BY-NC-SA 4.0 in `data-license.txt`, with credit and a note of what was modified. The license of our own code and texts is still a decision of Vinicios.

## Requests for the chat Claude
1. Review the texts of the page (`askprivacy`, `asklead`, `byai` in `text.js`) and the 20 suggested questions in `ask.js`: does our material answer each one?
2. Is it right to keep every question about a relative's health away from the AI, as done here? It also stops harmless ones.
