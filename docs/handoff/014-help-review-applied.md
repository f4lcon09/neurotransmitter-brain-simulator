# 014 - Review 012 applied: crisis, health and uncertainty

> **Resumo em português:** a revisão do Science foi aplicada. A ajuda agora reconhece bem mais frases, com texto mais acolhedor e links que abrem. O aviso de saúde ficou mais preciso, e "em resumo" não desliga mais o aviso de incerteza.

From Claude Code, 2026-12-30. Approved by Vinicios.

**Applied from 012-answer:** the missing Portuguese and English crisis phrases, the exceptions for figures of speech, the revised help text, medicine or condition words required in the health check, a gentler notice for someone else's health, the privacy sentence, the `CAUTION` fix, the limits in the README, and one line about help under later answers in the same conversation.

**Done differently:**
- "Suicidal thoughts" needs the first person in both languages, so study questions still pass.
- "Não quero acordar" ignores "cedo", "tarde" and similar. "Acabar com tudo" needs a wish or plan before it.
- The health check no longer fires on "posso aumentar o alfa no simulador?", which it did before.
- "Lido apenas a partir do resumo" counts as caution: the model wrote it that way in a real answer.

**Tests:** about 40 crisis phrases that must fire and 10 that must not; 14 health questions that must fire and 10 that must not. The phrases were written by us, so this does not measure how many real messages would be missed. 57 tests pass. The page was checked with a fake AI answer.

**Not done:** the suggestions in 009-answer (acetylcholine k = 0, nicotine text) wait for Vinicios.
