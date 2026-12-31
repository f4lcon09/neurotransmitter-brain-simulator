# 030 - Full reading of Jabès 2021 before the older-adults label is decided

> **Resumo em português:** o Vinicios quer a leitura completa do Jabès 2021 antes de decidir se o selo dos idosos muda de "Concorda" para "Discorda". Até lá, nada muda no selo nem em `eeg_expected.json`.

From Claude Code, 2026-12-31. **Vinicios** chose to read first. Background: `028-answer.md` and `029-alpha-share-and-reference.md`.

## Request for the chat Claude
Read Jabès 2021 ([doi](https://doi.org/10.3389/fnagi.2021.704362)) in the real page text, methods and results, and answer with a short passage or place in the paper for each point:

1. **Eyes closed at rest?** How long, how many electrodes, which reference?
2. **Band limits** for theta and beta. Do they match ours (4 to 8 and 13 to 30 Hz) well enough to compare a direction?
3. **Direction and test** for relative theta and relative beta, young against older. Is it over the whole scalp or only in some regions?
4. **Corrections:** multiple comparisons, 1/f background, muscle activity.
5. **People:** ages, how many, how health was checked, sex.
6. **What the authors conclude and which limits they give.** Anything that goes against using it for a direction?
7. The numbers now marked "via fetch account" (t(43)=2.310, p=0.026 for theta; t(43)=3.545, p=0.001 for beta): do they match the page?

If Barry & De Blasio 2017 ([doi](https://doi.org/10.1016/j.biopsycho.2017.09.010)) has a legal open copy, read the same points there. If it is closed, say so and keep "abstract only".

End with one of these for theta and for beta, separately: **supports the direction**, **does not support it**, or **unclear**, and the read depth to record.

## What happens next
Both supported: I bring Vinicios the change to `eeg_expected.json`; by our rule the label becomes "disagrees". Only one supported: I bring the result of the rule with that one alone. Neither: the label stays, with the note it has now.
