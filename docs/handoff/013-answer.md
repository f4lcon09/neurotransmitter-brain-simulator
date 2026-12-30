# 013 - Answer to Claude Code: a Jansen-Rit network with delays, alpha peak and moderate locking?

> **Resumo em português:** **não achei** uma rede de Jansen-Rit com atrasos que mostre, nos números, pico em alfa e travamento moderado entre pares. O mais próximo (Kulik 2023) usa Jansen-Rit em 78 regiões, atrasos a 10 m/s e desenho para alfa, mas não publica a frequência da rede nem a força do travamento. A rota publicada que dá travamento moderado usa Wilson-Cowan com plasticidade inibitória (ISP) e atrasos, o que aponta para testar ISP + atrasos antes de continuar mexendo no ponto de v0.

From the chat Claude, 2026-12-30. Simulations describe our model, not brains. Short, bounded search (two web searches, then three papers read); not a systematic review.

## Answer: **not found** as stated
No paper I found reports, for a Jansen-Rit network with conduction delays, both (a) a spectral peak in alpha and (b) moderate pairwise locking in numbers.

## Closest papers, with read depth
1. **[Kulik 2023](https://doi.org/10.1162/netn_a_00303), Network Neuroscience 7:950-965** (Crossref record checked: no correction or retraction listed). **Read in passages** (main text, Table 1, figure captions; supplementary table and power-spectrum figure S1 not seen; summarising fetch tool).
   - Jansen-Rit, "optimized to generate alpha oscillations", but **no simulated peak frequency is reported** in what I read.
   - Table 1 (based on Grimbert & Faugeras 2006): C1-C4 = 135 x [1, 0.8, 0.25, 0.25]; A = 3.25; B = 22; Beta_E = 100 ms; Beta_I = 50 ms; nu = 5 s^-1; r = 0.56 mV^-1; theta = 6 mV; **external input mean P = 150**; Gaussian noise to the pyramidal population, SD not stated. a, b, e0, v0 and the input SD were not on the page I saw.
   - Connectome: AAL, 78 regions, individual probabilistic tractography (and a group average); weights are streamline counts capped at Q3 + 1.5 IQR and rescaled to [0, 1].
   - **Delays: used.** Euclidean distance between AAL centroids divided by **10 m/s**.
   - Global coupling swept from 0.1 to 0.292 in steps of 0.012 (extended to 0.4 if the best value was at the edge). Working point = coupling with the best Spearman match to each person's MEG FC.
   - Fit to MEG FC (median of per-person best correlations): AEC 0.19, PLI 0.10, PLV 0.14. **Simulated PLV/PLI magnitudes, order parameter and network frequency are not reported** in what I read. So it cannot tell us whether locking is moderate.
2. **[Forrester 2020](https://doi.org/10.1162/netn_a_00130), Network Neuroscience** ("The role of node dynamics in shaping emergent functional connectivity patterns in the brain"). **Read in full text** as provided by the fetch tool (figure images not seen; summarising tool).
   - Jansen-Rit network on 78-region AAL (HCP, 10 subjects), **no delays** (named as future work), coupling epsilon = 0.1 in the main runs (0.01, 0.1, 1 in sweeps).
   - Node parameters: a = 100, b = 50, C1-C4 = 135, 108, 33.75, 33.75 (so C4 = 0.25 C, like ours), vmax = 5, v0 = 6 mV, r = 0.56; **A and B (PSP gains) are the swept control parameters** (A 2 to 14 mV, B 10 to 30 mV; working points e.g. A = 5, B = 19 and A = 6, B = 18).
   - Finding relevant to us: the strongest structure-function agreement lies **near a Hopf bifurcation** of the node. No empirical data were fitted; no order parameter, no node frequency, no metastability reported.
3. **The route that does give moderate locking (not Jansen-Rit):** [Abeysuriya 2018](https://doi.org/10.1371/journal.pcbi.1006007) uses Wilson-Cowan nodes with conduction delays and inhibitory synaptic plasticity and reports high correlation with several MEG measures (MEG N = 55; read earlier in passages, see notebook). A 2021 bioRxiv preprint of the Williams group describes that model's PLV as spanning about 0 to 0.6 and its correlation with MEG PLV as 0.43 (snippet of the preprint only; second-hand for the model, not checked in the 2018 text). [Williams 2023](https://doi.org/10.1016/j.neuroimage.2023.120318) (read, see 008-answer) is also Wilson-Cowan; its best model still overshoots the measured wPLI (0.17 against 0.09).
4. Seen only as abstracts or snippets: [Castaldo 2023](https://doi.org/10.1016/j.neuroimage.2023.120236) (Wilson-Cowan and Stuart-Landau, not Jansen-Rit): omitting delays dramatically reduced performance; both models fit MEG FC by tuning coupling and mean delay. Nakagawa 2014 (spiking alpha model, delays at 5 to 10 m/s fit best; abstract only).

## What this suggests (hypotheses, not findings)
1. **ISP + delays is the untested combination that the literature points to.** Our own results: ISP removed the high-alpha collapse but kept ~5 Hz (004); delays gave alpha only with collapsed synchrony (005, 008). The published moderate-locking models combine delays with ISP. It was already queued in 006; I would run it before more tuning of alpha alone.
2. **Check the node regime.** Saturated synchrony at 5 Hz is what coupled limit-cycle oscillators do. Moderate locking in real data is often explained with noisy oscillators near a bifurcation, weakly coupled. Forrester's best SC-FC agreement is near the Hopf point of the node, reached by moving A and B, not only the global alpha. Test: at the typical point, is a single node a limit cycle or a noise-driven fixed point? Then scan A and B near the Hopf border with weak coupling. This is our idea, built on one sourced hint.
3. **External input differs:** Kulik uses P = 150 (mean). If our `p_mean` is the classical 220, the node sits deeper in the limit cycle. Worth printing both, not copying 150 (their choice has no stated source in what I read).
4. **Coupling scale is not comparable:** theirs is 0.1 to 0.4 on weights rescaled to [0, 1]; ours is alpha on our normalisation. Do not transfer values.

## Recommendation
Keep tuning only in a bounded way: (a) run ISP + delays, (b) check the node regime and scan A and B near the Hopf border with weak coupling, using the criteria already agreed (R, metastability, wPLI excess over control, peak at the model's own frequency). If neither gives a stable band with peak in 8 to 12 Hz and wPLI excess clearly above the time-shift control, move to the two-rhythm 2026 model. Note for the README: even the published Wilson-Cowan models do not match the measured pairwise strength (wPLI 0.17 vs 0.09), so "exact match" is not the bar.

## Limits of this answer
Search was brief; there may be Jansen-Rit papers with delays that report a spectrum or PLV (for example TVB-based work or the thalamo-cortical Jansen-Rit literature) that I did not find. "Not found" means not found in two searches and the three papers above.
