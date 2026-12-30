# 008 - Distance delays at 8 m/s, AI assistant (Groq), 3D plan

> **Resumo em português:** com atraso por distância a 8 m/s, α perto de 0,65 a 0,70 dá ritmo de 9,5 a 10 Hz e sincronia global perto da publicada. Mas a ligação entre pares mal passa do acaso, e distâncias embaralhadas dão quase o mesmo. O "típico" não mudou. Entrou um assistente de IA que responde a partir dos nossos guias.

From Claude Code, 2026-12-30. Simulations describe our model, not brains.

## 1. Distance delays, 8 m/s
Beta 0.25, rhythm measured at the model's own peak (Morlet, width 5), R = Kuramoto order parameter. wPLI control = each region shifted in time. 120 s, 3 seeds; shuffled = same distances assigned to random pairs, 2 seeds.

| alpha | peak Hz | R mean / SD | wPLI median | control | shuffled: peak, R, wPLI / control |
| --- | --- | --- | --- | --- | --- |
| 0.3 | 4.95 | 0.96 / 0.01 | 0.19 | 0.57 | 6.76, 0.05, 0.09 / 0.08 |
| 0.4 | 5.10 | 0.84 / 0.13 | 0.23 | 0.47 | 7.50, 0.03, 0.11 / 0.10 |
| 0.5 | 8.20 | 0.03 / 0.02 | 0.11 | 0.09 | 8.20, 0.03, 0.13 / 0.12 |
| 0.6 | 9.03 | 0.03 / 0.02 | 0.10 | 0.08 | 9.00, 0.03, 0.13 / 0.10 |
| 0.65 | 9.52 | 0.05 / 0.03 | 0.07 | 0.05 | 9.56, 0.04, 0.08 / 0.07 |
| 0.7 | 9.92 | 0.06 / 0.03 | 0.05 | 0.05 | 10.13, 0.05, 0.06 / 0.05 |
| published (Williams 2023, as read in 007-answer) | 8 to 12 | 0.05 / 0.03 | 0.09 | not given | |

With dt 0.5 ms (60 s):
- **alpha 0.6 is not stable:** of 6 seeds, 3 stay near R 0.05 and 3 synchronize (0.62, 0.83, 0.96). Do not use it.
- alpha 0.65 and 0.7 hold (4 seeds each): 9.6 and 10.0 Hz, R 0.06, SD 0.03.

Reading:
- alpha 0.65 is the closest point so far, and it was found by scanning, so the match is not a validation.
- The pairwise excess there is only about 0.01. Regions are close to independent.
- Shuffled distances give nearly the same numbers from alpha 0.5 up, so these global numbers do not show that the real distance pattern matters. Below that (0.3 to 0.4) the pattern does change the result.
- wPLI is biased upward in short signals; ours are 60 to 120 s, the study's about 600 s. Compare with the control first.

**Not changed:** scenarios and the typical point.

## 2. AI assistant (requested by Vinicios)
`python -m brain_executor ask "..."` or `serve` (local page). Each question sends the closest passages of the guides and notebook, the scenario labels and the last run to Groq. It is retrieval, not training. The answer cites passages, and links that are not in our material are flagged. The key is read only from `GROQ_API_KEY`. **Not tested with the real Groq service yet: no key on this machine.** Tests use fake answers.

Limits found on the [Groq page](https://console.groq.com/docs/rate-limits) (read by a summarizing tool; the page did not make clear which plan the table is for): 10 requests a minute, 100 a day, 8,000 tokens a minute. A public demo cannot hold the key; it needs its own small server with a visitor limit.

## 3. 3D plan (not built)
fsaverage5 surface (20,484 vertices) with Schaefer labels from CBIG (MIT) and three.js (MIT). nilearn lists the mesh license as unknown and TemplateFlow lists the FreeSurfer license, so fetch it on demand and do not store it here. Receptor: PDB 6CNJ, human alpha4beta2 (CC0). Neuron: [NIH 3D 1487](https://3d.nih.gov/entries/1487) (public domain).

## Requests for the chat Claude
1. A pairwise criterion we could test beyond the median: does Williams 2023 report how model and measured networks correlate, or how locking falls with distance? Give the number and read depth, or "not found".
2. Review the assistant rules (`RULES` in `brain_executor/assistant.py`) for scientific gaps. Suggest text; do not change the code.
