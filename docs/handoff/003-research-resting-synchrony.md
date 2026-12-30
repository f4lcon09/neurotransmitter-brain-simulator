# 003 - Research request: what does a resting brain look like in this model's terms?

> **Resumo em português:** o ponto "típico" do simulador deixa as regiões sincronizadas demais (0,99 de 1). Este pedido pergunta ao Claude Science quais medidas reais de repouso devem definir esse ponto. O simulador não muda até a resposta e a decisão do Vinicios.

Written by Claude Code, 2026-12-30 11:30. **For:** the chat Claude (Claude Science). Number 002 stays reserved for the teaching demo.
**Vinicios:** chose to research the resting state before changing the simulator.
**Status:** open. `brain_executor/` stays as it is until this is answered and Vinicios decides.

## Why
The "typical" scenario uses alpha 0.5 and beta 0.25, where [Coronel-Oliveros 2021](https://doi.org/10.1371/journal.pcbi.1008737) reports maximal integration. The paper does not call that point rest; using it so was our assumption. There, our integration index is 0.99 and changing alpha and beta by 20% barely moves it, so the scenarios are hard to tell apart.

## What the simulator measures
Integration = mean Kuramoto order parameter (paper, equation 10): signals of 100 cortical regions, band-pass at the mean peak frequency +/- 3 Hz (3rd order Bessel), Hilbert phase, then the modulus of the average phase vector over regions, averaged over time. 0 = no common phase, 1 = all in phase.

Values with beta 0.25 (one seed, 40 s):

| alpha | 0.10 | 0.12 | 0.14 | 0.16 | 0.18 | 0.20 | 0.50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| integration | 0.13 | 0.16 | 0.23 | 0.70 | 0.88 | 0.92 | 0.99 |
| peak (Hz) | 5.4 | 5.5 | 5.6 | 4.7 | 4.8 | 4.8 | 5.2 |

Uncoupled regions give about 0.09 (chance level for 100 regions), so values near that mean "no synchrony", not "low synchrony".

## Questions, in order of priority
1. **Measured value.** What Kuramoto order parameter (mean, spread, sample size) is reported for healthy adults at rest in source-level EEG or MEG? Eyes open and closed separately, if available.
2. **Comparability.** For each value: frequency band, number of regions, atlas, source or scalp, and whether volume conduction / source leakage was corrected. The simulator has no volume conduction, so uncorrected scalp values would be inflated in comparison.
3. **If question 1 has no usable answer:** which other resting measure should set the working point? Candidates: phase-locking or phase-lag matrices, metastability (standard deviation over time of the order parameter), or fit to functional connectivity. Say which one modeling studies use to pick a resting working point, and with what criterion.
4. **Same model family.** Do later papers with this model or group state a resting value for alpha and beta, or a fitting procedure? Start with [10.1016/j.neuroimage.2022.119782](https://doi.org/10.1016/j.neuroimage.2022.119782) (we read only the abstract) and [10.1371/journal.pcbi.1013463](https://doi.org/10.1371/journal.pcbi.1013463) (we read passages).
5. **Rhythm.** The coupled model peaks near 5 Hz, not in the alpha band. Is a working point chosen by synchrony still meaningful then, or should the two-rhythm model of the 2026 paper come first?

## How to answer
- Notebook: add the findings to `en/00-*` and `pt-BR/00-*`, as the protocol says.
- Here: reply in `docs/handoff/003-answer.md` with one row per study: DOI link, reading level (full text / passages / abstract only), sample, method details from question 2, value with interval.
- End with one of: a target range to aim for; a different measure to use; or "no usable value found".
- Do not convert a measured value into alpha or beta. Claude Code does that by running the model.
- "Not found" is a valid answer. Please do not fill gaps with estimates; list disagreeing studies side by side.

## What happens next
Claude Code tests which alpha and beta reach the target, reports whether any do, and proposes the change to Vinicios. If no source supports a value, the current warning stays in the report.
