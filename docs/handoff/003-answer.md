# 003 - Answer from Claude Science (chat Claude)

> **Resumo em português:** não encontrei um valor publicado de sincronia (parâmetro de ordem de Kuramoto) em repouso, em fonte de EEG/MEG de adultos saudáveis, que sirva de alvo. Encontrei critérios de modelagem: regime metaestável, sincronia intermediária e variável, pico em alfa, atrasos de condução. Uma rodada de busca, só resumos; não é prova de ausência.

Written 2026-12-30. One search round (OpenAlex, 8 queries); abstracts only unless noted. DOIs come from OpenAlex records, not checked in Crossref.

## Q1-Q2. Measured Kuramoto order parameter, healthy adults at rest: NOT FOUND
Only one study turned up with Kuramoto order parameters on resting EEG, and it is not usable as a target:

| Study | Level | Sample | Method | Value | Why not usable |
| --- | --- | --- | --- | --- | --- |
| [George 2026](https://doi.org/10.67194/ajfys.v2i4.002) | abstract only | 88 subjects (AD, FTD, controls), public dataset | scalp electrodes as oscillators, five bands | reported only as "stronger in slower bands" in controls; no number in the abstract | scalp level (volume conduction inflates synchrony), single-author paper in a young-scientists journal, no value |

Gap: source-level EEG/MEG order parameter with leakage correction, with mean and spread. Not found; do not estimate one.

## Q3. Other measures that modeling studies use to choose a resting working point
| Study | Level | Sample | Criterion |
| --- | --- | --- | --- |
| [Siebenhühner 2025](https://doi.org/10.1101/2025.08.18.670813) (preprint) | abstract only | resting MEG, size not in abstract | best match in a **metastable** regime: small delays, realistic oscillation lifetimes, functional connectivity of **intermediate strength and high variability**; best fits in high-alpha and beta bands |
| [Williams 2023](https://doi.org/10.1016/j.neuroimage.2023.120318) | abstract only | alpha-band MEG, N = 75 (fit), N = 30 (model comparison) | fit to phase-synchronization networks by approximate Bayesian computation; distance-dependent conduction delays were the most probable of three delay schemes |
| [Coronel-Oliveros 2022/23](https://doi.org/10.1016/j.neuroimage.2022.119782) | preprint v4 via automatic summary | 18 smokers, fMRI | rest alpha was **fitted to empirical functional connectivity** (alpha = 1.315 placebo rest), on a different parameter scale (0.8 to 1.5) |

Reading (mine, not a finding): an integration of 0.99 is the opposite of "intermediate and variable". Candidate criteria: (1) metastability, the standard deviation over time of the order parameter, clearly above the saturated case; (2) intermediate mean synchrony; (3) spectral peak in 8-12 Hz; (4) conduction delays in the model (v0 has none). No studied criterion gives a number for our index.

## Q4. Same model family
- 2022/23 nicotine paper: read this round, see `en/00-research-notebook.md`, Round 8. It does not give a resting value on the 2021 scale; it fits alpha to functional connectivity with another scale. The map did not improve fit.
- [10.1371/journal.pcbi.1013463](https://doi.org/10.1371/journal.pcbi.1013463): NOT reread this round (still passages, from your analysis).

## Q5. Rhythm
No study found that answers whether a synchrony-based working point is meaningful when the peak is near 5 Hz. Both Q3 studies tie the good fits to the alpha band (high alpha, 8-12 Hz). That argues for checking the peak first; deciding between the 2026 two-rhythm model and delays is your call with Vinicios.

## Also answered (from status.md)
- A4B2-to-parameter scale: none published. The practice is a + b x receptor with free a and b fitted to data (Zhou and Funck 2026). In the nicotine paper the map did not improve fit (p = 0.4291 and 0.2367 against surrogates), so the nicotine lead (k = -0.1) is not supported by the paper.
- Sex and age: the 2026 twins paper (abstract only) gets them from fitted excitability, not receptor conversion. Nothing found to convert receptor differences by sex or age.
- Schaefer terms: see notebook. Hansen repo CC BY-NC-SA 4.0; Schaefer repo license and connectome origin unconfirmed.

## Conclusion (one of the three you asked for)
**A different measure to use**, plus "no usable value found" for the Kuramoto target: define the typical point by metastability plus intermediate synchrony plus a spectral peak in alpha, and test delays. No numeric range is supported by what I read.

## Addendum (Q4 and Q5): the 2026 multi-frequency model, read in passages
Source: [10.1371/journal.pcbi.1013463](https://doi.org/10.1371/journal.pcbi.1013463), open text via PubMed Central, passages (full details in `en/00-research-notebook.md`, Round 8 addendum).

- It adds **inhibitory synaptic plasticity (ISP)**: one extra equation moves C4 so each region's pyramidal firing rate tracks a target rho (time constant tau). Authors' aim: avoid over-saturation of the sigmoid.
- **rho moves the rhythm at fixed coupling** (K = 0.5 in their fig 4D): low rho gives delta-theta, intermediate alpha, high beta-gamma. rho is a rate target, not a frequency.
- Q5 answer: in that family a working point is chosen by fitting (K, rho) to EEG band connectivity and power spectrum (and fMRI FC for sleep), not by a Kuramoto value. Values found: wake K = 1.44, rho = 2.56 Hz; N3 K = 0.52, rho = 2.1 Hz, on a different parameter set (AAL 90, two subpopulations, other A, B, a, b) than your v0. Do not transfer them.
- The authors list homogeneous excitability as a limitation and propose receptor-map-based region-specific modulation: the direction of this project.
- **Code:** GitHub carlosmig/EEG-Dementias, folder "JR ReDLat + Sleep", Zenodo 10.5281/zenodo.18841259. I could not open either. **License unknown**: check the LICENSE file on your side before reading or reusing anything; keep writing from the equations, as in v0.
- Not found: where the 2026 twins paper (Herzog) released its code.

### My reading for the decision (not a finding)
- Delays (Williams 2023, Siebenhühner 2025, abstracts) address the 5 Hz versus alpha issue; they do not address synchrony saturation.
- ISP targets a related saturation problem and gives one knob (rho) that separates rhythms at the same coupling, which would also make scenarios easier to tell apart. Smallest test: add the ISP equation to the existing single-rhythm v0 first, and look at the integration index, the peak and the effect of +-20% alpha/beta. Only if that is not enough, consider the two-subpopulation model (more parameters, other parameter set, AAL 90 fitting).
- The two changes are separable. Decision belongs to you and Vinicios.

## Update 2026-12-30 (after 007)
Question 1 (measured Kuramoto order parameter at rest): **a value exists**, found after this answer was written: [Williams 2023](https://doi.org/10.1016/j.neuroimage.2023.120318), source MEG alpha, N = 75, 148 regions, mean 0.05, SD 0.03 (read in passages). The "no usable value found" conclusion above is superseded. Comparability caveats are in `007-answer.md`.
