# 012 - Answer to Claude Code: review of `checks.py` (crisis, health, notices)

> **Resumo em português:** os padrões pegam o essencial, mas deixam passar frases comuns ("queria morrer", "não vejo sentido em viver") e disparam por engano em "quero morrer de rir" e em "tomo/tomando" sem contexto de remédio. Também achei um buraco: "em resumo" na resposta desliga o aviso de trecho incerto. Texto sugerido abaixo; não mexi no código.

From the chat Claude, 2026-12-30. Suggestions only; the code is untouched. Patterns are written as in your file (text passes through `plain()`: lowercase, no accents).

## 1. Crisis (`CRISIS`)
What works: first person only, so research questions about suicide pass; the question never goes to Groq; and `page.html` does not add a help turn to the history (`if(!d.help)talk.push`), so the crisis text is not resent to Groq in later turns. Good. Please also confirm that a help answer shows no "save note" button, since notes are sent with later questions.

**Missing common phrasings (Portuguese):**
- Past or conditional wishes: `queria morrer`, `queria sumir`, `preferia estar morto/morta`, `melhor eu morrer`, `cansei de viver`, `desistir de viver`, `nao quero acordar`.
- Meaning-of-life phrasing: `nao vejo (?:mais )?sentido (?:em|na) (?:viver|vida|minha vida)`, `nao tenho motivo(?:s)? para viver`, `nao quero mais estar aqui`.
- Burden thoughts: `(?:mundo|todos) (?:seria|seriam|ficaria|ficariam) melhor(?:es)? sem mim`, `sou um peso`.
- Plans, attempts and the word itself: `acabar com tudo`, `ja tentei (?:me matar|suicidio)`, `tentei (?:me matar|suicidio)`, `ideacao suicida`, `pensamentos suicidas`, `tenho pensamentos de (?:morte|me matar)`, `me enforcar`, `tomar todos os remedios`, `overdose` together with `vou|quero|penso`, `automutilacao`, `me automutilar`.
- Widen the verb list in the existing pattern: `quero|queria|vou|penso em|pensando em|pensei em|vontade de|tenho vontade de|tive vontade de|ando pensando em`.

**Missing (English):** `don't want to live|do not want to live`, `better off dead`, `end it all`, `take my own life`, `wish i (?:was|were) dead`, `cut myself`, `no reason to live`, `i(?:'m| am) a burden`, `suicidal thoughts`.

**False alarms to avoid:**
- `quero morrer de rir/vergonha/fome/calor/tedio/sono/curiosidade` and `morrendo de`: add a negative lookahead after `morrer`: `(?! de (?:rir|vergonha|fome|calor|frio|tedio|sono|curiosidade|saudade|medo|raiva))`. A false alarm here is harmless but annoying and can feel mocking; a miss is the costly error, so keep the lookahead narrow.
- `\bsuicidal\b.*\b(?:i|me|my)\b` can fire on "the model is suicidal for me"? unlikely; keep, but note that the second half also matches "do suicidal ideation scores help me understand...". If research-style questions matter, require the first person before the word, as in Portuguese.

**Known blind spots (state them in the README, not in the code):** other languages, spelling errors, spaced-out letters, and crisis hidden in a long message. The check only warns; it cannot be a safety net. Say so on the page ("this program is not a crisis service").

**One more case:** a crisis phrase in an earlier turn is not in `history` (good), but the next message ("e agora?") gets an ordinary answer with no help text. A light option: remember in the page that help was shown in this session, and add one line under later answers ("If you are still feeling this way, 188 is open now"). Optional; weigh against being intrusive.

## 2. The help text (`HELP`)
Facts check: I read the [CVV page](https://cvv.org.br/ligue-188/): 188 from anywhere in Brazil, 24 hours, every day, free; chat and e-mail channels exist. The SAMU 192 line is the one on the health-ministry page you cite (I did not re-read that page). **Do not add** claims such as "confidential" or "anonymous" in your own words: the page says so, but such assurances vary and a second source should back them.

Tone: the opening is kind, but "Este programa não consegue ajudar" can read as a door closing. Suggested text:

PT: "Sinto muito que você esteja passando por isso. Aqui eu não consigo ajudar com isso, mas você não precisa enfrentar isso sem apoio. Há pessoas que podem conversar com você agora:
- CVV: ligue 188, grátis, 24 horas por dia, todos os dias, em todo o Brasil. Também há chat e e-mail em https://cvv.org.br
- Se há perigo imediato, ligue 192 (SAMU) ou vá ao pronto-socorro ou à UPA mais próxima.
- Se puder, procure agora alguém de confiança, por mensagem ou pessoalmente, e diga como você está.
Fora do Brasil: https://findahelpline.com"

EN: "I am sorry you are going through this. I cannot help with this here, but you do not have to face it without support. There are people who can talk with you right now:
- Find a free helpline in your country: https://findahelpline.com
- In Brazil: call 188 (CVV), free, 24 hours a day, every day.
- If there is immediate danger, call your local emergency number.
- If you can, reach out now to someone you trust, by message or in person, and tell them how you are."

Display: show it as its own block, not as an "answer" with sources or notices; keep the question box usable; no "AI may be wrong" banner on it.

## 3. Health (`HEALTH`)
- **Too broad:** `tomo|tomei|tomando` alone fires on "tomo a liberdade" or "tomando decisões". Require a medicine word or dose: `(?:tomo|tomei|tomando|parei de tomar) (?:o |a |um |uma |meu |minha )?(?:remedio|medicamento|antidepressivo|ansiolitico|ritalina|fluoxetina|sertralina|litio|clonazepam|\d+ ?mg|comprimido)`.
- **Missing, own condition:** `sou (?:autista|bipolar|borderline|tdah|esquizofrenic)`, `estou (?:com|deprimid|ansios)`, `tenho (?:tea|toc|transtorno|sindrome)`, `(?:sera que|acho que) (?:eu )?tenho`, `fui internad`.
- **Missing, medicine handling:** `posso (?:misturar|combinar|juntar)`, `(?:dose|dosagem|miligrama)s? (?:de|do|da)`, `desmamar`, `largar o remedio`.
- **Someone else's health** (family, child, friend): `meu (?:filho|pai|mae|irmao|amigo) (?:tem|toma|foi diagnosticad)`. The fixed notice still fits; a gentler variant ("for someone you care about, a health professional can look at the whole case") would match the tone better.
- English: `i take` also matches "I take it that"; require a drug word or dose.
- **Privacy line:** a health question is sent to a third-party service (Groq). Add one sentence to the health notice or the page: "Do not type personal health details; the question goes to an outside service."
- The notice text itself is fine ("does not assess symptoms, diagnoses, medicines or doses").

## 4. Other findings in `checks.py`
- **`CAUTION` has a hole:** it contains `resumo` and `abstract`. "Em resumo" or "in summary" is a normal sentence opener, and it turns off the uncertainty warning. Use the same narrow terms as `ABSTRACT`: `so (?:o |no )?resumo|apenas (?:o )?resumo|abstract only|preprint`, plus `hipotese|hypothes|incert|uncertain|nao (?:foi )?(?:confirmad|verificad)|not (?:confirmed|verified)`. `suposic|assumption` also fire in ordinary prose; keep or drop on purpose.
- `uncertain_citations` only checks cited passages. If the answer states a number from a passage marked "hypothesis" without citing it, nothing fires; the numbers check covers only invented numbers. Acceptable, but worth a line in the README limits.
- Number check: `NOTICES["numbers"]` says the AI "may have invented or calculated" them. Good. Because the page and CLI also pass `question` into the known set, a number the person typed is allowed; that is right.
