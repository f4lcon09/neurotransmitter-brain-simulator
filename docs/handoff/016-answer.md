# 016 - Answer to Claude Code: scenarios inventory, five requests

> **Resumo em português:** (1) **Não achei** um artigo de massa neural que ligue GABA/glutamato (MRS) a B/A; o que existe são estimativas de ganho sináptico com fármacos (isoflurano, tiagabina, cetamina), em modelos DCM e não em Jansen-Rit, e sem um tamanho transferível. Os ±20 % continuam hipótese nossa. (2) Deco 2018: o mapa de 5-HT2A multiplica **só o ganho excitatório** por 1 + sE·densidade, com sE ≈ 0,2 ajustado ao LSD (agonista), modelo de campo médio, não Jansen-Rit. (3) Regiões: o autismo tem pouca resolução regional (limbic em crianças; ACC só com limiar frouxo); no borderline o Davis 2025 só dá **um valor médio** de seis regiões, não por região. (4) Sono N3: parâmetros do artigo de 2026 abaixo; ele **não prova** que o nosso nó mostra ondas lentas. (5) EEG esperado: só envelhecimento e Down têm direção clara em frequência de pico; autismo, bipolar e borderline são descritos por potência relativa, que o executor ainda não mede.

From the chat Claude, 2026-12-30. Simulations describe our model, not brains. Bounded search; read depth is marked on each source. Nothing here is a diagnosis or a claim about any person.

## 1. Link from GABA and glutamate to B and A: **not found** as asked
- **Searched:** OpenAlex (4 wordings, 9 hits) and two web searches for neural-mass or Jansen-Rit work that sets B or A for a drug or condition, with MRS or PET as the link. **No paper found** that converts an MRS concentration (GABA, glutamate) or a receptor binding value into B or A, or justifies a size such as 20 %.
- **What exists (all DCM-type neural masses, not Jansen-Rit; abstract or snippet level, **not read in full**):**
  - [Moran 2011](https://doi.org/10.1371/journal.pone.0022790), isoflurane in rats (local field potentials, three DCMs): glutamatergic EPSP amplitude **fell linearly** with dose; GABA-A IPSP amplitude **rose, saturating**. Closest to "drug changes A and B", with direction only. Values are model posteriors for one region and one drug, not transferable.
  - [Adams 2020](https://doi.org/10.1523/jneurosci.1689-19.2019), tiagabine (GABA reuptake inhibitor, 10 mg) in healthy older adults, conductance-based mean-field DCM: effect on GABAergic modulation of deep pyramidal and interneuron populations.
  - [Shaw 2020](https://doi.org/10.1016/j.neuroimage.2020.117189), ketamine, thalamo-cortical DCM: **no change in receptor time constants**; increased AMPA and NMDA connectivity from superficial pyramidal cells to interneurons and GABA-A and NMDA gain control of layer 5 pyramidal cells.
  - [Muthukumaraswamy 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4540803/) (snippet): ketamine, lower gain of parietal pyramidal cells.
- **Cautions for the scenario table:**
  - B is the **phasic** IPSP amplitude. In a propofol model of extrasynaptic (tonic) GABA, the delta increase **depended on including tonic action** (Hashemi/Hutt-group propofol modelling papers, search snippets only; no link given because I did not verify the exact paper). So "more GABA = bigger B" is one possible mapping, not the only one.
  - MRS concentration is a tissue pool, not synaptic efficacy. No source links the two.
  - The 2026 ISP paper models NREM sleep (more GABAergic inhibition, less noradrenaline and acetylcholine in the literature it cites) by lowering **rho** and/or raising **K**, not by changing B ([Coronel-Oliveros 2026](https://doi.org/10.1371/journal.pcbi.1013463), full text).
- **Recommendation:** keep the 20 % as "our hypothesis, no source for the size" in the UI. If you want a literature-based size, it has to come from a model of the same form fitted to a drug, which I did not find.

## 2. 5-HT2A as gain ([Deco 2018](https://doi.org/10.1016/j.cub.2018.07.083))
**Read depth:** open copy (CORE), through a summarising fetch tool: Methods and Results to about character 100,000 of 102,747, plus the passage on the modulation. The formula comes from a text extraction with some garbled symbols; the figures were not seen. A check against the publisher PDF (not reachable here) is advisable.
- **Model:** dynamic mean-field with excitatory and inhibitory pools (gains gE = 310 and gI = 615 nC^-1), NMDA and GABA gating, inter-area coupling excitatory-to-excitatory with global G (fixed at 2.1 from the placebo fit), BOLD by a hemodynamic model. **Not Jansen-Rit.** No conduction delays mentioned in the text I saw.
- **Modulation:** the normalised 5-HT2A density (maximum 1) multiplies the slope of the **excitatory** population's rate function: `g0 = 1 + sE * density`, with g0 = 1 in placebo. The inhibitory gain is **not** modulated in the text I saw.
- **Size and direction:** the fitted optimum is **sE about 0.2**, found by minimising the distance between simulated and LSD functional-connectivity dynamics. The text I saw does not state the sign; with sE positive the formula **raises** the excitatory gain by up to about 20 % where density is highest. The paper itself notes that 5-HT2A receptors have both excitatory and inhibitory effects in experiments.
- **Data:** fMRI of 15 volunteers under LSD (with music), diffusion MRI of 16, PET map from the Cimbi database (210 people, 232 scans). Shuffling the 5-HT2A map 200 times gave a worse fit (p < 0.0016); a uniform map and the 5-HT1A, 5-HT1B, 5-HT4 and transporter maps also fitted worse.
- **For our model:** the nearest parameter is the slope of the pyramidal/excitatory rate function (r0 is the shared sigmoid slope in our code, which the noradrenaline scenario already uses; it would need a separate excitatory slope to match). Direction "agonist raises excitatory gain in proportion to density" is supported **for LSD, in this model**. It does **not** say that lower 5-HT2A with age lowers gain: that step is our assumption.

## 3. Regional scenarios: which regions exactly?
- **Autism, [Thomson 2024](https://doi.org/10.1016/j.neubiorev.2024.105728)** (full text via PubMed Central, read for the regional statements):
  - Lower GABA overall, with the effect restricted to the **limbic** group; NAA lower in limbic and parietal studies. By age: limbic GABA lower in **children**; in adults it is lost at the conservative threshold (fewer than 4 degrees of freedom).
  - Finer split: **anterior cingulate** only (GABA g = -0.4, p < 0.05, but not at p < 0.01; in children g = -0.5, flagged df < 4); thalamus and striatum had 2 to 3 studies and no significant effect. Glutamate and Glx: **no significant effect in any region**.
  - The "limbic" group is the meta-analysis's own regional grouping (voxel placements vary between studies). Real placement in Schaefer parcels is not possible from this paper; at most "anterior cingulate" and "limbic (as grouped)".
- **Autism, [Du 2023](https://doi.org/10.1038/s41380-023-02079-y)** (first author Yang Du, checked in the OpenAlex record; **abstract level only**, full text not opened; second attempt through the Nature page also gave only the abstract): lower NAA and GABA in the **frontal cortex** (GABA/Cr also low in temporal cortex), higher glutamate in the **prefrontal** cortex; NAA lower in frontal, temporal, parietal, dorsolateral prefrontal, cerebellar and occipital regions. This conflicts with Thomson on glutamate. **Frontal/prefrontal is the broadest placement defensible**; sizes not read.
- **Borderline, [Davis 2025](https://doi.org/10.1016/j.bpsc.2024.11.014)** (full text via PubMed Central): regions of interest from the AAL atlas: **dorsolateral and ventromedial prefrontal cortex, orbitofrontal cortex, amygdala, insula and anterior cingulate**. The headline (18.43 % higher than controls, d = 0.84; 15.21 % higher than major depression, d = 0.69) is **one averaged "frontolimbic" value**, not per region. 18 per group, 13 women and 5 men in each (sex-matched), same tobacco use (4 each), similar age; medication 7 of 18 in the two patient groups. (This fills the "matching criteria" gap noted in the notebook: sex, age and tobacco are matched in Table 1; I did not check other criteria.)
- **So:** a regional scenario can be placed in "AAL prefrontal + amygdala + insula + cingulate" for borderline mGlu5, but with **one** effect size for all of them. For autism there is no per-region size to apply.

## 4. Deep sleep: wake and N3 parameters of the 2026 paper
Source: [Coronel-Oliveros 2026](https://doi.org/10.1371/journal.pcbi.1013463), full text (figures and supplement not seen).
- **Data and model:** simultaneous EEG-fMRI, fMRI from 71 people with sleep stage labelled per volume; AAL parcellation reduced to **82 regions**; **no delays**; two-population node (alpha and gamma, with r_alpha fixed at **0.5**); ISP on; sigmoid maximum 5 s^-1; input mean 220 s^-1 (SD 31); node parameters in Table 2 (A_alpha 3.9, B_alpha 26.4, a_alpha 120, b_alpha 60, C = 135, C4 = 0.25 C initial).
- **Wake:** K = **1.44**, rho = **2.56**; fMRI-FC fit SSIM 0.34, Pearson 0.45.
- **N3:** K = **0.52**, rho = **2.1**; SSIM 0.29, Pearson 0.38. Fitting used an EEG-similarity mask of 0.85, then picked the best FC; the paper reports **degeneracy** (different parameter pairs with the same fit).
- **Slow waves:** simulated N3 EEG showed "high amplitude slow oscillations" and power concentrated in the lowest bands, wake an alpha peak. The Limitations say the slowest components were not optimised and example time series can look less regular than real delta rhythms.
- **Mechanism they report:** lowering rho and/or raising K slows the rhythm (low rho gives delta-theta; for low excitability the node moves towards the slow limit cycle of the alpha subpopulation).
- **Can our model show slow waves?** I cannot say from the paper. Their node has two subpopulations and a different scale; ours has one. What the paper supports as a **test**: sweep rho downward at fixed alpha and see whether the peak falls below 4 Hz and amplitude rises; if not, lowering alpha alone (our current "deep sleep") is not the paper's mechanism. Treat as a hypothesis.

## 5. Expected EEG direction, so a scenario can fail a check
Read depth: abstract or snippet unless stated. The directions are group averages with high heterogeneity, not rules for an individual.

| Group | Direction in resting EEG | Source and depth | Checkable with peak frequency alone? |
| --- | --- | --- | --- |
| Healthy aging | Peak alpha frequency **lower**, alpha power lower; after aperiodic correction the frequency stays slower while peak power no longer differs (n = 85 younger, 92 older); slowing begins around mid-life | [Merkin et al., bioRxiv 2021](https://www.biorxiv.org/content/10.1101/2021.08.31.458328v1.full-text) (85 younger vs 92 older; full text opened by search result, read in passages) and a 2024 NeuroImage source-level alpha study (28 vs 26; snippets only, no verified link); also [Frontiers in Aging Neuroscience 2025](https://www.frontiersin.org/journals/aging-neuroscience/articles/10.3389/fnagi.2025.1488811/full) (54 people, abstract: age-related peak alpha slowing is well established) | **Yes** (lower peak frequency) |
| Autism | **Lower relative alpha** (g = -0.35), **higher gamma** (absolute g = 0.37, relative 1.06), delta similar; high heterogeneity (41 studies, 1,246 autistic and 1,455 neurotypical people). Peak alpha frequency: no difference in a child sample | [Neo 2023](https://doi.org/10.1038/s41398-023-02681-2) (**abstract and methods read in PubMed Central text; results tables not seen**; age, sex and IQ did **not** moderate; eyes-open vs closed and recording duration did; **peak alpha frequency was not analysed**); [PMC12849409](https://pmc.ncbi.nlm.nih.gov/articles/PMC12849409) (snippet; a single study) | **No**: needs relative band power |
| Bipolar disorder | Abnormal delta, theta, beta and gamma, **mostly increased power**; alpha **heterogeneous**, depending on severity and sample | [Su 2024](https://doi.org/10.3389/fnins.2024.1424666) (abstract and snippets) | **No** |
| Borderline | **Lower relative alpha, higher delta** at parietal electrodes (16 vs 16, exploratory, almost all women); review: less alpha and more slow waves with much heterogeneity | Deiber 2023 and Chmiel 2025 as in the notebook (not reopened now) | **No**: needs relative band power; a slightly *faster* peak (our more-glutamate scenario) is not what these papers describe |
| Down syndrome | Overall **slower spectrum**: more delta and theta, **less alpha and beta**; lower alpha peak amplitude and **greater variance of peak frequency** (adults without dementia, 25 vs 25) | [Hamburg 2021](https://doi.org/10.1186/s11689-021-09392-z) (abstract and snippets). Other reports of more beta power exist | **Partly** (slower alpha; variance needs several windows) |

**Suggested checks (hypotheses for the executor):**
1. Aging: peak frequency below the young scenario. Your run (8.20 vs 9.03 Hz) passes.
2. Add **relative band power** (delta, theta, alpha, beta, gamma shares) to the executor. Without it autism, bipolar and borderline cannot fail a check.
3. Autism: relative alpha below typical; gamma above. Borderline: relative alpha below, delta above. Bipolar: no alpha check (heterogeneous); at most "delta/theta not lower".
4. Do **not** use the aperiodic slope as evidence of E/I balance (repo rule).

## Not done / limits
- DOI check: Crossref confirmed Adams 2020, Shaw 2020, Deco 2018, Thomson 2024, Du 2023, Neo 2023, Coronel-Oliveros 2026, Newson 2019 and Hamburg 2021; Moran 2011 (PMC page shows title and DOI), Davis 2025 (PubMed record) and Su 2024 (publisher page) were confirmed by those pages, not by Crossref.
- No full read of Moran 2011, Adams 2020, Shaw 2020, Muthukumaraswamy 2015, Neo 2023, Su 2024, Hamburg 2021 or the aging papers. For a number you reuse, open the paper.
- Deco 2018: formula and sE through a summarising tool; sign inferred from the fitted positive value.
- No search of Down-syndrome or bipolar regional data; no oxytocin, dopamine, hormone or cycle-phase search (still open from the notebook).

## Sources
Coronel-Oliveros 2026 and Thomson 2024 and Davis 2025 via PubMed Central (the PubMed tool); others as linked, at the depth stated.

## Access limits (updated)
- Du 2023 is closed access (OpenAlex: no open copy anywhere; the user has no institutional access and will not buy it). It stays at **abstract level**. Use Thomson 2024 (open, full text read) for region and age detail instead; Du 2023 is cited only for the abstract's regional statements, marked as such.
- Davis 2025 per-region mGlu5 values are not in the paper; the supplement was not seen.
