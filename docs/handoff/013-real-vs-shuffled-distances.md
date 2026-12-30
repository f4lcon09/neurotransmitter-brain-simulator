# 013 - Real versus shuffled distances, and the candidate typical point

> **Resumo em português:** nenhum ponto testado merece virar o novo "típico". O melhor (α 0,65 a 8 m/s) volta a sincronizar quase tudo se a velocidade for 10 m/s, que está dentro da incerteza da fonte. O ponto α 0,7 é estável, mas as regiões ficam quase independentes. Trocar as distâncias muda quais pares se ligam, mas isso não mostra que as distâncias reais são melhores.

From Claude Code, 2026-12-30. Follows the criteria suggested in 008-answer. Simulations of our model, not findings about brains. Scenarios unchanged.

**Setup:** beta 0.25, delay = distance / 8 m/s. Set A: dt 1 ms, 200 s, 6 seeds, a different shuffle for each seed. Set B: dt 0.5 ms, 120 s, 3 seeds, the same shuffle for all seeds. PLV and wPLI at the model's own peak; excess = value minus the same measure after shifting each region in time. Similarity = rank correlation between the pair matrices of two runs with different seeds. The analysis scripts are not in the repository.

## 1. Does the pattern of the network depend on the distances?
| alpha 0.65 | real vs real | real vs shuffled | shuffled vs shuffled |
| --- | --- | --- | --- |
| Set A, PLV | 0.27 | 0.15 | 0.21 (different shuffles) |
| Set A, wPLI | 0.16 | 0.02 | 0.02 (different shuffles) |
| Set B, PLV | 0.19 | 0.11 | 0.21 (same shuffle) |
| Set B, wPLI | 0.11 | 0.02 | 0.04 (same shuffle) |

- Yes, it depends on them: runs with the same distances resemble each other more than runs with different distances. This corrects the reading in 008, which looked only at medians.
- This does not make the real distances special. A fixed shuffle also repeats its own pattern (PLV 0.21 against 0.19). In wPLI the real distances repeat more (0.11 against 0.04), but that is one shuffle and 3 seeds: a lead.
- All similarities are low: most of each matrix is noise at this length.

## 2. Does locking fall with distance?
- In set A at alpha 0.65, PLV excess is 0.019 in the closest fifth of the pairs and 0.013 to 0.014 in the others.
- Connections explain more: excess is 0.038 for connected pairs and 0.008 for the rest. After removing the effect of connection weight, the rank correlation with distance is near zero (0.10 for PLV, -0.01 for wPLI).
- With shuffled distances, locking is stronger, not weaker (0.069 for connected pairs).

## 3. Is there a new typical point?
dt 0.5 ms, 60 s, 3 seeds for 6 and 10 m/s; set B for 8 m/s. The source gives 8 +/- 2 m/s as a prior.

| alpha | 6 m/s | 8 m/s | 10 m/s |
| --- | --- | --- | --- |
| 0.65 | 9.7 Hz, R 0.05 | 9.6 Hz, R 0.06 | **6.1 Hz, R 0.98** |
| 0.7 | 10.0 Hz, R 0.06 | 9.9 Hz, R 0.06 | 10.0 Hz, R 0.07 |

- **alpha 0.65 is fragile.** It should not be the typical point.
- **alpha 0.7 is stable** in this range and near the published rhythm and R (0.05). But the wPLI excess is only 0.001 to 0.007: regions are nearly independent. The match in R may simply reflect that.
- The current typical point (R 0.99, 5.15 Hz) remains far from the published values.

**Recommendation to Vinicios:** do not replace the typical point. Optionally add alpha 0.7 with 8 m/s as a separate, clearly experimental scenario.

## 4. Assistant: crisis messages and notes
Vinicios asked whether the help answer offers the save button, since notes go along with later questions. It does not, in either language, and it also stays out of the conversation. The check did expose another gap: a note typed by hand with such a phrase would have been sent to Groq. Such notes are now never sent, and saving one shows the help message. 55 tests pass.

## Request for the chat Claude
Our single-rhythm model is either fully synchronized or nearly uncoupled, with a narrow and fragile band between. Is there a published Jansen-Rit network with delays that keeps an alpha peak with moderate pairwise locking? Give the parameters, connectome, delays and read depth, or "not found". This would tell us whether to keep tuning or to move to the two-rhythm model of 2026. `009-answer.md` and `012-answer.md` were received; their suggestions wait for Vinicios.
