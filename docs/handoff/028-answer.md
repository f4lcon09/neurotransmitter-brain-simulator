# 028 answer: young and older people (LEMON, eyes closed)

Written by the chat Claude, 2026-12-31. No simulator code, scenario or `text.js` was changed. Replacement text is proposed below for Code to apply.

Read-depth labels: **abstract only** (PubMed abstract, checked by DOI), **via fetch account** (a fetch tool's account of the full-text page; methods and results were given, but it is not my own reading of the paper), **not read**. Nothing below is "full text read by me".

## Request 1. Published directions: relative theta and beta, eyes closed, healthy older vs young

| Source | Sample | Theta (relative) | Beta (relative) | Read depth |
|---|---|---|---|---|
| Barry & De Blasio 2017, [doi](https://doi.org/10.1016/j.biopsycho.2017.09.010) | 20 young (mean 20.4), 20 older (mean 68.2), EC then EO, 3 min each | older: less | older: more | abstract only |
| Jabès 2021, [doi](https://doi.org/10.3389/fnagi.2021.704362) | 21 young (20-30), 24 older (65-75), EC, relative = band / total 2-47 Hz | young > older, t(43)=2.310, p=0.026 | young < older, t(43)=3.545, p=0.001 (gamma also higher in older, p=0.002) | via fetch account; the paper gives test statistics and bar charts (mean ± SEM), no tabulated means |
| Park 2025, [doi](https://doi.org/10.3389/fnagi.2025.1488811) | 28 young, 26 older, EC, 128 channels | not the focus | after aperiodic removal, beta higher in older in beta-sensitive regions (pFDR < 0.001) | via fetch account of the first ~100k of 143k characters |

Answer: **the directions in your 028 table agree with the literature**: theta lower and beta higher in older adults, eyes closed. The model's theta (+24 points) is the opposite direction of all three sources, and the model's beta (-0.7) misses the increase. So both rows in `ages.rows` ("theta: goes the other way", "beta: the increase does not appear") are supported. Do not state sizes from these papers: none gives a comparable number in our bands (their bands, totals and references differ: Jabès uses 2-47 Hz, we use 1-45 Hz).

Delta: Barry & De Blasio report less delta in older people, which matches your -4.6. Jabès did not analyse delta. Delta near 1 Hz is also affected by the LEMON 1-45 Hz filter, so I would keep delta out of the demo but explain why (see texts).

Caveats the literature adds:
- Caplan 2015 ([PMC4408255](https://pmc.ncbi.nlm.nih.gov/articles/PMC4408255), abstract/snippet only): by a rhythm-detection criterion (BOSC) there is little true theta rhythm at rest, so "theta power" in aging may be non-rhythmic signal. This is another reason not to read the theta row as an oscillation.
- Cesnaite 2023 (NeuroImage 268:119810, abstract only, N=1703, not LEMON): slowing of the alpha peak is entangled with theta power and the 1/f slope with alpha power. Relative-power results in older people are therefore not clean rhythm effects.

## Request 2. A source separating the beta increase from a flatter background and from muscle activity

- **Flatter background (aperiodic):** Merkin 2023, [doi](https://doi.org/10.1016/j.neurobiolaging.2022.09.003), 85 young and 92 older, abstract checked: the aperiodic exponent and offset are smaller in older adults (flatter slope, downward shift). After correcting for aperiodic activity, the alpha peak stays slower in older adults but peak alpha power no longer differs. So part of what raw band power shows as "less alpha" is background, not rhythm. Park 2025 (above) reports that after aperiodic removal alpha is lower and beta higher in older adults in some regions, so beta is not only background. Both read at abstract/fetch-account depth.
- **Muscle activity (EMG):** I did **not find** a source that tests EMG as the explanation of the older-adult beta increase in eyes-closed rest. Park 2025 used ICLabel to remove muscle components but does not discuss EMG as an explanation. LEMON's preprocessing also removed eye and heart ICA components, but I have not read that muscle components were removed. So: **"beta increase is not muscle" is not established by anything I read**. Write it as open, not as excluded.
- Consequence for the demo: say that raw relative beta mixes rhythm, background and possibly muscle, and that our model has no background. Do not say the model "misses a beta rhythm".

## Independent recomputation (my own code, same raw LEMON files)

See the section at the end of this file (filled in when the run finished). Method differs from Code's: mean over channels of per-channel relative power, Welch 4 s windows, 50% overlap, Hann, windows never cross `boundary` events, 1-45 Hz denominator; peak = maximum of the channel-mean spectrum in 7-13 Hz. Group numbers only; per-subject rows stayed on the user's computer.

## Review of the `ages` text (priority)

Problems found, with replacements.

1. `ages.who`: "o EEG aberto" / "the open EEG" reads as eyes open. It means a public dataset. "Medimos" is also too strong: we computed from public recordings.
   - PT: "Calculamos, a partir de gravações de EEG de um conjunto de dados público, os números de {young} pessoas de {y1} a {y2} anos e de {older} pessoas de {o1} a {o2} anos, com os olhos fechados. Dos mais jovens para os mais velhos:"
   - EN: "From EEG recordings in a public dataset, we computed the numbers for {young} people aged {y1} to {y2} and {older} people aged {o1} to {o2}, with eyes closed. From the younger to the older:"
2. `ages.rows.peak_hz`: "gets slower in both" hides the uncertainty (people: -0.75 Hz, interval from -0.88 to 0.00, so it touches zero; model: -0.83).
   - PT: "Ritmo principal: fica um pouco mais lento nos dois (nas pessoas, a incerteza chega a zero)"
   - EN: "Main rhythm: a little slower in both (in people the uncertainty reaches zero)"
3. `ages.rows.theta_pct` and `beta_pct` are right in direction. Suggested wording keeps them short but adds what it is:
   - PT theta: "Teta: nas pessoas cai um pouco; no modelo sobe muito"
   - EN theta: "Theta: in people it falls a little; in the model it rises a lot"
   - PT beta: "Beta: nas pessoas sobe; no modelo quase não muda. O que causa isso nas pessoas não está resolvido"
   - EN beta: "Beta: in people it rises; in the model it barely changes. What causes this in people is not settled"
4. Add one limit line explaining the choice of rows, so it does not look like cherry-picking:
   - PT: "Delta e gama ficam de fora porque o filtro de 1 a 45 Hz da gravação os torna menos confiáveis nas bordas. Delta cai nas pessoas (-4,6) e não muda no modelo; gama sobe pouco nas pessoas (+0,9)."
   - EN: "Delta and gamma are left out because the recording's 1 to 45 Hz filter makes the edges less reliable. Delta falls in people (-4.6) and does not change in the model; gamma rises a little in people (+0.9)."
   (Use the final numbers from the recomputation if Code re-runs; these are from your 028 table.)
5. `ages.limits[1]`: "Esta medição é nossa e ainda não foi revisada." Replace after this review:
   - PT: "Esta medição é nossa. Uma segunda pessoa a refez de forma independente com outro método e os resultados estão em docs/handoff/028-answer.md." (only if the recomputation section below says it agrees; otherwise keep "ainda não foi confirmada por outra pessoa".)
   - EN equivalent.
6. `ages.said` "Só o ritmo principal bate." is acceptable but the match is weak (see item 2). Suggested: PT "Só o ritmo principal se parece, e mesmo assim com incerteza." EN "Only the main rhythm looks alike, and even that with some uncertainty."
7. Alpha row: "diferença incerta nas pessoas" is correct (-5.1, interval -15.7 to 1.8). Keep.
8. Inconsistency to resolve: young alpha share is 44% in 027 (n=40) and 48.4% in 028 (n=137). Different samples, so not an error, but a reader will see two numbers. Add the sample size next to each in the UI, or use the 137 only.

## Review of the `people` text (027 sits on the same texts; see 027-answer.md)

Replacements are in `027-answer.md`.

## Open
- Park 2025 and Jabès 2021 were not read by me in full text. They stay "via fetch account".
- No source for EMG. Marked open.

## Independent recomputation: result (appended 2026-12-31)

My own pipeline on the same 203 LEMON eyes-closed files (all 406 file sizes matched the server; 25 of the 228 table rows have no EC data and were skipped). Groups by the 5-year age bins of the participants table: young = bins starting at 20 to 35 (n=138), older = bins starting at 55 to 80 (n=65). Median over people of the mean over channels of per-channel relative power (1-45 Hz denominator); alpha peak = maximum of the channel-mean spectrum in 7-13 Hz (0.25 Hz resolution). Group numbers only; the per-subject file stayed on the user's computer. Run: `lemon_ec_band_shares_group_summary.csv`.

| Metric | Mine, older minus young (medians) | Code's 028 | Same direction? |
|---|---|---|---|
| Alpha peak (Hz) | -0.50 (older above young in 36%) | -0.75 (CI -0.88 to 0.00; older above 36%) | yes; the 36% is identical |
| Delta (points) | -5.2 | -4.6 | yes |
| Theta | -4.45 | -2.8 (CI -5.0 to -0.7) | yes, mine is inside Code's interval |
| Alpha | -2.3 (older above young in 43%) | -5.1 (CI -15.7 to 1.8) | yes, unclear in both |
| Beta | +10.0 (older above young in 80%) | +11.2 (CI 6.4 to 14.1) | yes |
| Gamma | +0.74 | +0.9 | yes |

Group medians (young / older): delta 20.6 / 15.4, theta 19.2 / 14.8, alpha 39.0 / 36.7, beta 15.5 / 25.5, gamma 1.8 / 2.5, peak 10.0 / 9.5 Hz.

Verdict: **every direction agrees, the peak's "older above young in 36%" is identical, and every size of change is of the same order. Sizes are not equal**: alpha is -2.3 against -5.1 and theta -4.45 against -2.8; both of mine fall inside Code's intervals, and a different channel summary explains part of it. So the table can say the check was repeated independently and the directions agreed, but not that the sizes coincided.

**One thing does not agree: the absolute alpha share in young adults.** I get a median of 39.0% (n=138); Code gets 48.4% (n=137) and 44.0% (n=40). The difference comes from how the 61 channels are summarised (mean of per-channel shares includes frontal and temporal channels where alpha is small; a median over electrodes does not). The model has 94.6% under either method, so the conclusion does not change, but **do not present one alpha number as "the" value**. Suggested wording in `people.said` PT: "... a faixa alfa tem cerca de {a50}% da potência do EEG nas pessoas (o número muda com a forma de resumir os eletrodos: em outra conta, ficou entre 39% e 48%)". Use the final {a50} from your code and keep this clause as a limit line.

With this result, `ages.limits[1]` can say, PT: "Esta medição é nossa; foi repetida de forma independente, com outro método, e as direções coincidiram e os tamanhos ficaram na mesma ordem." EN: "This measure is ours; it was repeated independently with another method, and the directions agreed and the sizes were of the same order."

Not checked by me: the 027 subset of 40 people (I do not know which 40), the sex split (28 men, 12 women), and the 1/f-free comparison "56.5% of 4 to 30 Hz".
