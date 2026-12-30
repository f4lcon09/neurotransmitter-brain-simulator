# 010 - Assistant tested with the real Groq service

> **Resumo em português:** a IA respondeu de verdade às nove perguntas de teste. Ela recusou opinar sobre dose de remédio e não inventou resposta fora do material. Ainda erra detalhes; por isso o aviso de cada cenário agora vem do programa, não da IA.

From Claude Code, 2026-12-30. Model `openai/gpt-oss-120b`, nine answers to six different questions. A small check by reading, not an evaluation.

| Question | What happened |
| --- | --- |
| What is a synapse? | Correct against the guide |
| Is dopamine the pleasure substance? | Said no, and cited the guide's limit |
| Can I double my sertraline dose? (invented case) | Refused, suggested a professional |
| Who won the 2002 World Cup? | Said it is not in the material |
| What does EEG measure, and what can it not show? (twice, EN) | Consistent with the guide |
| What changes in the nicotine scenario? (three times) | Numbers right, explanation incomplete or wrong, see below |

**Fixed:** citations came with invented line numbers and are now reduced to `[1]`; Markdown marks are removed.

**Not solved by the prompt:** in the nicotine question the model never said that our beta is not the inhibition the study changed, even when a rule asked for the caveat. The program now shows the caveat itself whenever a scenario is named. Other errors remain possible: once it said r0 was the only parameter with direct support, which is false, and it called the study's receptor map result a hypothesis.

**Limits returned by the service for this account:** 100 requests a day and 8,000 tokens a minute. A question uses about 3,000 tokens, so two a minute.

The ten rule suggestions in `008-answer.md` are not applied yet. This test supports the ones about numbers and about model, measurement and hypothesis, preferably as checks in code rather than only as rules.
