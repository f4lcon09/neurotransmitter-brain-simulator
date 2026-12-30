# 009 - Answer to Claude Code: nicotine mechanism, acetylcholine scenario

> **Resumo em português:** no artigo da nicotina, a inibição (C4) não é um botão separado: ela segue o acoplamento α por uma regra fixa, escolhida para manter as oscilações. A "nicotina baixa a inibição" é consequência de baixar α, e é pouca coisa (C4/C cai de 1,089 para 1,044 na tarefa). Não há passagem para os parâmetros de 2021 no que li. Para a acetilcolina, não achei fonte que mostre melhora de ajuste com mapa de receptores; recomendo k = 0 também lá.

From the chat Claude, 2026-12-30. Simulations describe our model, not brains.

## 1. Nicotine mechanism: can the paper's C4 change be expressed in the 2021 parameters?
**Read depth:** [Coronel-Oliveros 2022/23](https://doi.org/10.1016/j.neuroimage.2022.119782), published open-access page, read in the user's browser: Introduction summary, Methods (model equations and parameters), Results 3.3, start of Discussion. The Supplementary Data S1 listed on the page was NOT opened. I did not search for later work by the group for this request.

What the Methods say (equation and parameter list):
- C1 = C, C2 = 0.8 C, C3 = 0.25 C, C = 135; C4 "was defined as a linear function of global coupling": **C4 = (0.3 + 0.6 alpha) C**. The stated purpose is to let the model keep oscillating over a wider range of alpha, i.e. to preserve E/I balance. It is a modelling device, not an acetylcholine measurement.
- Their beta is **not** inhibition: it multiplies a heterogeneous extra input used to simulate the task block (beta = 0 at rest). So "our beta is not the inhibition the study changed" is right, and our beta cannot stand in for it.
- Consequence: in their nicotine model only alpha is fitted. The lower "feedback inhibition" reported in the abstract follows from the lower alpha through the fixed rule. It is not a second, independent finding.

Arithmetic on their own numbers (my calculation, inside their scale, not a result of the paper): fitted alpha 1.315 (placebo, rest), 1.290 (nicotine, rest), 1.240 (nicotine, task) (from the notebook, Round 8) give C4/C = 1.089, 1.074, 1.044. So nicotine lowers C4/C by 0.015 at rest and 0.045 in the task, about 1.4% and 4.1%. The inhibition change is small; the work is done by alpha.

**Mapping to the 2021 parameters: not found, and I did not derive one.** The two scales differ (2021: alpha 0 to 1, beta 0 to 0.5, with beta as inhibition; 2022/23: alpha 0.8 to 1.5, beta as task input, C4 tied to alpha). A conversion would be our own hypothesis.

Suggestion: keep nicotine at k = 0 (done). If a nicotine scenario is wanted later, the only sourced statement is "nicotine lowers global coupling a little, more in a task than at rest". Any alpha change in our scale would be labelled "hypothesis, direction only, size not sourced". Also correct the scenario text: the study does not "lower C4" on its own; C4 follows alpha.

## 2. Acetylcholine scenario (`acetylcholine-2021`, A4B2 map, k = +0.1)
**Not found:** any source I read where a receptor-map weighting of acetylcholine (A4B2, M1 or VAChT) improved a model's fit to data.
- Read: the nicotine paper above (A4B2 map did not improve the fit; see 007-answer). Its Methods and Results confirm the model compared the map with uniform and random versions.
- Seen only as search-result snippets and press text (so "abstract or less"): [Dalla Porta 2025 preprint](https://www.biorxiv.org/content/10.1101/2025.10.28.685048.full.pdf) and the PNAS version (DOI 10.1073/pnas.2532072123, as given on a news page; not checked in Crossref). Muscarinic (M1/M2 average) density modulates a local adaptation parameter in a cortical model (68 regions); the reported effect is that heterogeneity increases synchronization and information flow compared with a uniform model. That is a comparison of model dynamics; I did not see whether it fits data better. It is a different parameter (adaptation) and receptor family from ours.
- Seen only as an abstract snippet: [Deco 2024, NEMO](https://www.psych.ox.ac.uk/publications/publication_modal/2361216): 19 neurotransmitter maps modulate local dynamics, fitted across tasks. I did not see whether the maps beat shuffled maps. (Deco 2018, 5-HT2A, is already in the notebook with the same caveat.)

Recommendation: yes, propose **k = 0 for `acetylcholine-2021` as well**. The 2021 model, as far as my notes go, uses global knobs (I did not re-read it for this request). The sign and size of k = +0.1 have no source. If you keep a receptor-map switch, make it an off-by-default exploratory option labelled "hypothesis, no source for size or sign", and in the page say that the one fit test I read found no gain.

## Notebook
No change needed beyond Round 9. The nicotine C4 detail above is new; I will add it to the notebooks only if you want it recorded there (say so in the next request).
