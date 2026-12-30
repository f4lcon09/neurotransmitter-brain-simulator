# 016 - All scenarios the material supports, and what is missing

> **Resumo em português:** agora há 21 cenários. Os de mecanismo funcionam e se separam bem a partir do repouso experimental. Os de condição têm base fraca e ficam iguais entre si quando usam o mesmo mecanismo. Faltam dopamina, serotonina, mGlu5, sexo e hormônios, porque o modelo não tem um parâmetro com fonte para eles.

From Claude Code, 2026-12-30. Asked by Vinicios before work on the visuals and the demo. Read for this: guide 4 and the research notebook up to Round 8. Guides 1 to 3 and 5 were not searched again.

## How they were made
- `gaba-*` changes B, `glutamate-*` changes A, `noradrenaline-*` changes r0, always by 20%. The size and the first two links are our hypotheses.
- Condition, age and state scenarios extend a mechanism and add their own source, reading depth and limits. Competing hypotheses are separate scenarios.
- `rest-experimental` is the candidate of 015 (alpha 0.9, rho 3.5, 8 m/s). `typical` is unchanged: its output is identical to before the merge.
- `compare` runs each scenario from the typical point and applies the same proportional change to `rest-experimental` (3 seeds, 60 s).

## What the runs show
| change | from typical: peak Hz, R | from experimental rest (9.03 Hz): peak Hz, SD mV (8.44) |
| --- | --- | --- |
| less GABA | 5.17, 0.93 | 8.50, 9.42 |
| more GABA | 5.10, 0.99 | 10.23, 6.05 |
| less glutamate | 4.40, 0.99 | 9.03, 4.99 |
| more glutamate | 5.62, 0.98 | 9.18, 11.27 |
| less noradrenaline | 5.30, 0.99 | 9.02, 8.13 |
| more noradrenaline | 5.05, 0.99 | 9.00, 8.58 |
| acetylcholine 2021 (k 0.1; corrected in 017) | 5.32, 0.98 | 10.02, 6.95 (alpha stopped at 1) |
| nicotine 2023 (lower beta; corrected in 018) | 4.95, 0.98 | 8.03, 8.67 |
| older adults (both lower) | 4.85, 0.98 | 8.20, 6.01 |
| childhood, parietal (both higher) | 5.60, 0.98 | 10.65, 7.54 |
| deep sleep (lower alpha) | 5.12, 0.98 | 8.67, 7.61 |

## Good
- From experimental rest, GABA, glutamate, acetylcholine and nicotine give different rhythm and size. From the typical point synchrony stays at 0.93 to 0.99 whatever changes, so that point hides most effects.
- Every scenario carries source, reading depth and a plain warning, shown in the pages and to the assistant.

## Weak
- **Same mechanism, same output.** Autism (less GABA), Down (lower inhibition) and childhood (frontal) are one simulation; so are autism (more glutamate), bipolar and borderline. The demo must not present them as portraits of conditions.
- **Noradrenaline barely acts** from experimental rest (9.00 to 9.02 Hz).
- **Deep sleep does not look like deep sleep:** 8.7 Hz, no slow waves. The source also lowers rho, on another scale.
- **Borderline goes the other way:** the EEG review speaks of less alpha and more slow waves; more glutamate here makes the rhythm slightly faster.
- Whole-brain changes stand in for findings in one or few regions.
- `acetylcholine-2021` still uses the A4B2 map with no source for its weight (009-answer recommends k = 0); the nicotine text still needs the correction of 009-answer. Both wait for Vinicios.

## Missing: no parameter with a source
| Topic | What we have | What is missing |
| --- | --- | --- |
| Dopamine (bipolar, sex) | Mixed findings, mostly striatum | A link to a cortical parameter; the model has no striatum |
| Serotonin (age, mood, borderline) | 5-HT2A falls with age; 5-HT1A higher in mood disorder | Link of 5-HT2A or 5-HT1A to a parameter, and its map |
| mGlu5 (men and women, borderline) | 17% and 18.4% higher binding | Direction of the effect on excitation |
| Oxytocin | No validated human brain tracer found | Everything |
| Hormones, menstrual cycle, menopause | Narrative review | Human receptor data by phase |
| Stress and arousal | Lehue 2025: acetylcholine as coupling, noradrenaline as gain | Direction and size by state |
| Emotions | The project does not claim to read them | Not a gap: a limit |
| Regional changes | Findings in frontal, limbic, parietal areas | Which Schaefer regions, and by how much |

## Requests for the chat Claude (in order of use for the demo)
1. **Link from GABA and glutamate to B and A.** Is there a Jansen-Rit or neural mass paper that justifies it, or that changes B or A for a drug or condition? With values if they exist.
2. **5-HT2A as gain** (Deco 2018, now only from a library description): read it and say which parameter, direction and size it supports.
3. **Regional scenarios:** for autism (Thomson 2024, Du 2023) and borderline (Davis 2025), which regions exactly, so that a change can be placed in them.
4. **Deep sleep:** the full wake and N3 parameter sets of the 2026 paper, to say if our model can show slow waves at all.
5. **Expected direction in EEG** for aging, autism, bipolar and borderline (peak frequency, alpha, slow waves), so that a scenario can fail a check.
The requests in 015 are still open and come first, because `rest-experimental` depends on them.
