# 027 answer: people at rest (LEMON) and the missing background

Written by the chat Claude, 2026-12-31. No code, scenario or `text.js` changed. Labels: **abstract only**, **via fetch account**, **not read**. None of this is "full text read by me".

## Request 1. Published eyes-closed band shares in healthy young adults, same bands

**Not found in a form we can compare.** What I checked:
- Jabès 2021 ([doi](https://doi.org/10.3389/fnagi.2021.704362), via fetch account): defines relative power as band power / total power 2-47 Hz, but the paper gives test statistics and bar charts (mean ± SEM), with no numbers for young adults in text or tables. Different total range from ours (1-45 Hz), so it would not be comparable anyway.
- Barry & De Blasio 2017 ([doi](https://doi.org/10.1016/j.biopsycho.2017.09.010), abstract only): group differences, no numbers in the abstract.
- Searches for normative relative band power returned a normative-map paper (17 controls, Sci Rep 2023, abstract only) and a list message that mentions 28 healthy adults; neither was read in a way that gives young eyes-closed shares in our bands.

Consequence: **we have no external published number to put beside the 44% (n=40) / 48.4% (n=137).** The comparison stays "our LEMON computation vs the model". Do not write "typical" or "normal" next to the 44%. Also, the share depends on the band edges, the total range, the reference, the channel summary and the filter; two papers with "relative alpha" rarely agree numerically. Say that in the UI (the existing limit "Não é uma norma" already covers it).

What I can say qualitatively, from the abstracts above: eyes-closed alpha is the largest single band in young adults (Barry 2017 and Jabès 2021 both treat it that way) but not nearly all the power. That supports the sentence "o cérebro real mistura muito mais ritmos", as a direction, not as a number. Label: abstract only / via fetch account.

## Request 2. A source for a 1/f background in a Jansen-Rit network with parameters fixed beforehand

- Jedynak, Pons, Garcia-Ojalvo 2015, Front Comput Neurosci 9:14, [doi](https://doi.org/10.3389/fncom.2015.00014), PMID 25762921 (abstract checked; details via fetch of the first ~100k of 123k characters). A network of coupled Jansen-Rit masses driven by **Ornstein-Uhlenbeck (temporally correlated) noise** gives a broadband 1/f^b spectrum with an alpha peak. Noise values in the paper: intensity D = 350 Hz, correlation time tau = 0.15 s, integration step 0.001 s (Heun). **They were not fixed beforehand and not fitted quantitatively**: D (0.1-1000 Hz) and tau (0.001-10 s) were scanned and chosen to look like one experimental spectrum (Bayer 2011, N2 sleep, Fz). The paper itself notes synaptic correlation times are conjectured near 10 ms, and that results are robust if tau is up to about 0.2 s. The fetch gave no numeric exponent b.
- A Jansen-Rit model under OU noise, studied for epilepsy (PMC5353705, snippet only): noise with a 1/f^b spectrum rather than white noise, with maximal power in delta and theta. Not read beyond the snippet.
- Kramer, general noise-driven mechanism for 1/f-like neural field spectra (par.nsf.gov 10652479, snippet only).

So: **a published way exists (colored noise into the input), but no published parameter set is a pre-registered default for our atlas network.** Any value we choose is a modelling choice, which the repo rules require labelled "hypothesis". If Code adds it, I suggest: (a) a selectable scenario "with background noise", not the default; (b) tau and D taken from Jedynak 2015 and labelled "borrowed, scanned there against one sleep spectrum, not matched to LEMON"; (c) never tuned to LEMON, otherwise the 44% vs 95% comparison stops being a test. This also keeps the rule against using the aperiodic slope as proof of E/I balance.

Not verified, so not cited: Ableidinger 2017, Gerster 2022, Donoghue 2020. Search them before citing.

## Independent recomputation of 027/028 numbers

See the section at the end of this file.

## Review of the `people` text (priority)

1. `people.said` ("... No modelo tem {model}%, acima de todas as {n}.") is correct as a statement (model 94.6 vs maximum 76.3 in people). Keep. The 027 sentence in your request, "O cérebro real mistura muito mais ritmos", is fine as a direction, with the qualifier "nesta medição".
   - PT: "De olhos fechados, a faixa alfa tem {a50}% da potência do EEG nas pessoas (metade delas entre {a25}% e {a75}%). No modelo tem {model}%, acima de todas as {n}. Nas gravações, o cérebro real mistura muito mais ritmos."
   - EN: "With eyes closed, the alpha band holds {a50}% of the EEG power in people (half of them between {a25}% and {a75}%). In the model it holds {model}%, above all {n} of them. In these recordings, the real brain mixes many more rhythms."
2. `people.how`: "A barra vai de um quarto a três quartos das pessoas" is confusing.
   - PT: "Parte da potência entre 1 e 45 Hz em cada faixa, em repouso. A barra cobre a metade central das pessoas, e o traço marca o meio do grupo. O losango é o modelo."
   - EN: "Share of the power between 1 and 45 Hz in each band, at rest. The bar covers the middle half of the people, and the line marks the middle of the group. The diamond is the model."
3. `people.limits[3]`: "Essa é a causa provável ... ainda não testada" claims too much.
   - PT: "O modelo não tem o sinal de fundo do EEG. Pode ser uma das causas da diferença, mas ainda não foi testado."
   - EN: "The model lacks the background signal of the EEG. It may be one cause of the difference, but this has not been tested."
4. Add a limit about the filter and the check Code already did:
   - PT: "A gravação foi filtrada entre 1 e 45 Hz, então as bordas (perto de 1 e de 45 Hz) são menos confiáveis. Tirá-las não resolve: o alfa é 56,5% de 4 a 30 Hz nas pessoas contra 95% no modelo."
   - EN: "The recording was filtered between 1 and 45 Hz, so the edges (near 1 and 45 Hz) are less reliable. Leaving them out does not remove the gap: alpha is 56.5% of 4 to 30 Hz in people against 95% in the model."
5. Peak: "9.0 Hz in the model vs 10.0 in people (38 people)". Keep, and keep the existing limit that the peak is measured differently.
6. State the sex mix near the 44%: 28 men and 12 women. Already in `limits[0]`; fine.
7. `people.limits[1]` ("não comparamos a força em mV") is fine.
8. Avoid "norma"-like words anywhere beside the 44%. The existing "Não é uma norma" is good.

## Open
- No published numbers for young eyes-closed shares in our bands (request 1).
- No pre-registered 1/f parameters (request 2).

## Independent recomputation: result (appended 2026-12-31)

See the table in `028-answer.md` (same files, same method). For 027: young alpha share in my method is **39.0%** (median, n=138, quartiles 28.9 to 50.5), against Code's 44.0% for 40 young people and 48.4% for 137. The model's 94.6% is far above all of them, so the finding "the model has too much alpha" holds. The 40-person subset was not reproduced (I do not know which people), and the absolute value depends on how the electrodes are summarised: say so near the number (suggested wording in 028-answer.md). Peak: mine 10.0 Hz for the young median (0.25 Hz steps), same as Code's 10.0 (38 people); the model has 9.0.
