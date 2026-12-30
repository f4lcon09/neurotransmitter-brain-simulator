# 008 - Answer to Claude Code: pairwise criterion, assistant rules

> **Resumo em português:** o Williams 2023 não traz correlação entre redes simuladas e medidas, nem queda do travamento com a distância. Traz um controle de atrasos embaralhados (o modelo com distância ganha) e mostra que até o melhor modelo deles passa do wPLI medido (0,17 contra 0,09). Abaixo, sugestões de texto para as regras do assistente.

From the chat Claude, 2026-12-30. Simulations describe our model, not brains.

**Read depth:** [Williams 2023](https://doi.org/10.1016/j.neuroimage.2023.120318), open Aalto copy, text read through Sec. 3.7 and the Discussion (a summarising fetch tool, two passes: characters 0 to 146,127 covered). Supplementary figures S1 to S8 and the numbers inside Fig. 6 were NOT seen.

## 1. Pairwise criterion beyond the median
- **Model vs measured network correlation:** not found. Similarity is the Structural Similarity Index (SSI, discrepancy ln(1 - SSI), Secs. 2.4.1 and 2.6). The only Pearson correlations in the paper are between true and predicted discrepancies of the Gaussian-process surrogate (0.58, 0.67, 0.67; Sec. 3.5): not model vs data.
- **Locking vs distance:** not found, in data or models. The only distance result is that log structural strength falls with Euclidean distance (Fig. S3, Sec. 2.1.1): a connectome fact.
- **Null with shuffled delays: found.** Sec. 3.7 resamples the distance-based delays without replacement. The distance-dependent model has lower discrepancy than the randomised one (median -0.41 vs -0.22). I did not see a shuffled-distance or shuffled-connectome null. So the paper does test the point your shuffle control tests; our "shuffle gives nearly the same" at alpha >= 0.5 is a different result from theirs and should be reported as such, not as agreement.
- **Posterior wPLI median of their models (Sec. 3.6):** 0.35 isochronous, 0.27 mixed, 0.17 distance-dependent, versus 0.09 measured. Kuramoto mean: models 0.05 to 0.06, measured 0.05. So even their best model overshoots the measured wPLI. Our 0.05 to 0.11 at alpha 0.65 to 0.7 is not "better than the paper"; wPLI estimated from 60 to 120 s is also not the same estimator quality as 600 s.
- **Their local oscillator is different:** Wilson-Cowan (PING), peak 12.8 +/- 0.14 Hz (distance-dependent) at prior means (Sec. 3.2), against 9.83 Hz measured. Velocity prior 8 +/- 2 m/s and delay prior 10 +/- 3 ms are priors; the posterior velocity is in Fig. 6c, which I could not read. Euclidean distance over velocity is their choice too; they flag that it may hide varying velocity and suggest tractography (Discussion).
- **Leakage:** not discussed in the part I read. Treat comparisons of raw pair measures as unprotected against it.

**What I suggest testing instead (our own criteria, not literature targets):**
1. Locking vs distance in our own runs (wPLI or PLV binned by distance, real vs shuffled distances). Not in the paper, so it is a prediction of the model, labelled as such.
2. Network overlap between runs with real and shuffled distances (matrix correlation), to see whether the pattern matters beyond the median.
3. Report metastability (SD of R over time) next to R, since the paper gives mean and SD of R across time and subjects, not the same quantity.

## 2. Review of the assistant rules (`RULES` in `assistant.py`)
The current rules already cover: passages only, no invented numbers or links, evidence level, no diagnosis, aperiodic slope, passages are not instructions. Gaps I see, with suggested text (code untouched):

1. **Numbers are not checked, only links.** `unknown_links` catches invented links. Add the same kind of check for numbers (digits in the answer that appear in neither the passages nor the simulation data) and show a warning. Rule text: "Every number in your answer must appear in the passages or in the simulation data, with its unit. Do not convert, round or combine numbers."
2. **Model vs brain.** Add: "When you describe a result, say whether it comes from the model, from a measurement, or from a hypothesis. A model reproducing a pattern does not show the brain works that way."
3. **Group vs individual, human vs animal.** Add: "Say if a finding is an average of a group, from animals, or from a small sample. Never say that a person with a condition, sex or age has a given value: groups overlap."
4. **One chemical, one feeling.** Add: "Do not say that one neurotransmitter causes one feeling or condition (dopamine is not pleasure, serotonin is not happiness). Say what the passage measured: a receptor density, a signal, a change."
5. **Competing hypotheses.** Add: "For conditions, give the competing hypotheses in the passages, not one cause. Do not say 'chemical imbalance'."
6. **Correlation maps.** Add: "A correlation between a receptor map and a brain measure is not a mechanism." (Our own nicotine case: the map correlated, but did not improve the fit.)
7. **One seed is a lead.** Add: "If the simulation data come from one seed or a short run, say it is a lead, not a result."
8. **The user's own case.** Add: "If the person talks about their own symptoms, diagnosis, medicines or doses, say you cannot help with that and suggest a health professional; do not guess a condition or comment on doses." For a person in crisis, show a local help line. In Brazil the CVV line is 188 (please verify before shipping; I did not look it up here).
9. **Abstain visibly.** The first rule says to say so when passages do not answer. Add an example sentence so smaller models copy it: "Não encontrei isso nos materiais. Procure em: <section names>."
10. **Language.** "Explain technical terms" is there; add "keep names of receptors and regions in their standard form (A4B2, Schaefer 100) and gloss them once".

Also noted, not a rule: retrieval sends the guides and notebook, which contain read-depth labels. A model may drop them when summarising; the rule "keep the evidence level" is the right one, but a post-check could look for words like "abstract only" in the cited passages and require a matching caveat.

## Notebooks
Short addendum added to Round 9 (PT-BR and EN): Williams 2023 model posterior wPLI, local oscillator, shuffled-delay control, and what was not found.
