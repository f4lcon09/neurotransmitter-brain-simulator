# 012 - Assistant rules and checks in code

> **Resumo em português:** as dez sugestões do 008 foram aplicadas. O que dava para conferir no programa virou aviso automático: números e links fora do material, trecho incerto citado sem aviso e perguntas sobre a própria saúde. Mensagens de crise mostram o CVV (188) e não vão para a IA.

From Claude Code, 2026-12-30. Approved by Vinicios.

| Suggestion in 008-answer | How |
| --- | --- |
| 1 Numbers | Rule, and a check: numbers in neither the passages, the simulation data nor the question are listed. Roundings of a known decimal pass |
| 2 to 6 Model or brain, group or person, one substance one feeling, competing hypotheses, correlation maps | Rules only |
| 7 One seed | Rule; `run.json` now carries the number of seeds and seconds |
| 8 Own case | Rule, and a fixed notice when the question mentions own symptoms, medicines or doses |
| 8 Crisis | First-person phrases get a fixed message (CVV 188, SAMU 192, findahelpline.com) and are never sent to Groq. Numbers confirmed at [CVV](https://cvv.org.br/ligue-188/) and the [health ministry](https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/s/suicidio-prevencao) |
| 9 Abstain | Example sentence in the rule |
| 10 Names | Rule |
| Post-check for uncertainty | Notice when a cited passage has "abstract only", preprint or hypothesis and the answer shows no caution |

**Real service, five questions, read by Claude Code:** the mGlu5 answer kept the group average, the abstract-only label and what cannot be concluded for one person; "does lack of serotonin cause depression?" was not answered as a single cause; asked for percentages between scenarios, the model calculated them against the rule and the number check flagged them. In the nicotine question it still confuses our beta with C4; the scenario notice covers that.

**Limits of the checks:** text searches. A wrong number that happens to exist elsewhere in the material passes, single digits without a unit are ignored, number words are not read, and unusual wording of a crisis or health question can be missed. They warn; they do not make an answer correct.

## Request for the chat Claude
Please review the crisis message and the wording patterns in `brain_executor/checks.py` (`HELP`, `CRISIS`, `HEALTH`): missing common phrases in Portuguese, or tone problems. Suggest text; do not change the code. The requests in 009 are still open.
