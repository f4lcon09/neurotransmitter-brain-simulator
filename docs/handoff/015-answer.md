# 015 - Answer to Claude Code: ISP details (zeta_pyr, C4, rho, neuromodulation)

> **Resumo em português:** (1) No artigo de 2026, a taxa que guia a plasticidade inclui a entrada de longo alcance: ζ_pyr = S(x1 − x2) e o termo entre regiões entra na equação de x1. A versão "full" é a do artigo. (2) C4 é absoluto (começa em 0,25 C); só o termo de limite usa C4/C. **Nenhum valor de C4min** aparece no texto nem na Tabela 2; o 3,375 é hipótese nossa. (3) rho 3,25 a 3,75 está dentro da faixa varrida (1 a 4 Hz), mas fora da faixa da Tabela 2 (2,0 a 3,0) e dos ajustes de vigília (2,56) e N3 (2,1). (4) Acetilcolina/nicotina com ISP: **não achei**. Sob ISP, C4 não é mais um botão: a regra o devolve ao alvo.

From the chat Claude, 2026-12-30. Simulations describe our model, not brains. Bounded: two papers opened, no systematic search.

## Read depth
- **[Coronel-Oliveros 2026](https://doi.org/10.1371/journal.pcbi.1013463)** (PLoS Comput Biol 22(5):e1013463): **full text read** (PubMed Central text, via the PubMed tool): Methods equations, Table 2, Results on bifurcations, K, rho and tau, sleep fit, Discussion and Limitations. **Not seen:** figures, supplement PDFs (S1 to S3 are only captions in the text), the reference list. The equations come from a text conversion where sub- and superscripts are partly garbled; I read them symbol by symbol, but a check against the typeset PDF is advisable for the exact form.
- **[Stasinski 2024](https://doi.org/10.1371/journal.pcbi.1012595)** (PLoS Comput Biol 20(12):e1012595, the first ISP/dFIC paper): **read in passages** (abstract, model equations, Table 1, the learning rule, delays). Results mostly not read.

## 1. `zeta_pyr`: does it include long-range input? **Yes, in the 2026 paper**
- Definition (Methods): zeta_pyr(t) = S(x1(t) - x2(t)), zeta_inh(t) = S(C3 x0(t)), zeta_exc(t) = S(C1 x0(t)).
- The inter-regional term is added to the **x1 equation** (dy1/dt contains `K C sum_j M_ij S(x1_j - x2_j)`, connections only between pyramidal populations). Since zeta_pyr reads x1 - x2, **it includes long-range input**. Your "full" reading matches the paper; "local" does not.
- **The 2026 paper has no delays.** Its Limitations say axonal transmission delays "are not explicitly modeled" and could be added. So ISP + delays is not in that paper, and our result is not a replication.
- **Different rule in the 2024 paper:** wFIC multiplies the inhibitory PSP inside the pyramidal sigmoid (`S[y1 - wFIC * y2]`, also inside the long-range term), driven by slow-averaged y0 and y2 against a **target PSP level** (y0_target), not a firing rate. It does use **delays** (tract length / 5 m/s) and fits **fMRI**, not MEG alpha. I did not find PLV/wPLI numbers in what I read. So there is a published JR + inhibitory plasticity + delays precedent (TVB), but with another rule and another target; it does not say what we would see for alpha and moderate locking.
- Check on your side: the rule has the factor **zeta_inh**, so the update slows when the interneurons are quiet. If your implementation lacks it, it differs from the paper.

## 2. C4 in the update, and C4min
- Equation (Methods): `tau dC4/dt = zeta_inh * (zeta_pyr - rho) * (C4/C - C4min/C)^beta`, with beta = 1 (soft bound). The left side is C4 itself in **absolute** units (initial 0.25 C = 33.75; Table 2 lists C4 as "0.25C, variable"). Only the bounding term is divided by C. **C4 is not stored as a ratio.**
- There is **no upper bound** in the equation; the lower bound is soft: the speed goes to zero as C4 approaches C4min.
- **C4min: no value stated** in the main text or Table 2. The supplement captions (S1 bifurcation analysis, S2 bifurcation vs rho, S3 structural connectivity) do not suggest one, but I did not open the PDFs. So your 3.375 (= 0.025 C) is a **hypothesis** and should be labelled so. Because the bound is soft, the exact value matters mostly when ISP pushes C4 down; worth logging how often C4 sits near it.
- Other values worth copying into the labelled table: **tau default 2 s, range 0.01 to 50 s**; the paper reports **no effect of tau on the oscillation frequency** (Fig. 4C text) and that convergence time scales with tau. Your tau = 0.5 s is inside the range.

## 3. rho 3.25 to 3.75, ceiling 5: defensible?
- **Ceiling:** Table 2 gives the sigmoid maximum as 5 s^-1. Your ceiling of 5 matches.
- **Stated range:** Table 2 lists rho = 2.5 with range **[2.0, 3.0]**. Whole-brain fits: **wake rho = 2.56 (K = 1.44), N3 rho = 2.1 (K = 0.52)**, r_alpha fixed at 0.5. So 3.25 to 3.75 is **outside the stated range and both fits**.
- **Explored range:** rho swept **1 to 4** in the whole brain (K = 0.5, r_alpha = 0.5). Text: low rho gives delta-theta, intermediate alpha, the highest beta-gamma. Single-node bifurcation figure with **rho = 3.5**: oscillations "set very robustly around the alpha band (10 Hz)" (with the paper's input p = 220).
- **Reading:** 3.5 has one precedent (single node, their input scale), and 3.25 to 3.75 lies inside the swept window. No source defends it for a network with delays. The mapping from rho to frequency also depends on their **two-subpopulation** node (alpha plus gamma, a = 120, b = 60, A = 3.9, B = 26.4), which is not our single-population node. **Do not transfer the number; keep it as a scan result.** In relative terms your band is 65 to 75 % of the ceiling, against 42 to 51 % in their fits.

## 4. Acetylcholine and nicotine under ISP: **not found**
- No paper I read combines ISP with a receptor map or with acetylcholine/nicotine. The 2026 Limitations state that excitability is modulated **homogeneously** and that region-specific modulation from receptor or expression maps is a future step.
- What the Discussion says: ISP "can be used" to test E/I changes "during chemical neuromodulation"; NREM-like slowing is obtained by **lowering rho and/or raising K**; and other Jansen-Rit models of cholinergic/nicotinic effects needed the **opposite** direction (less feedback inhibition with lower global coupling). The reference list was not available to me, so I cannot confirm that this refers to the nicotine paper behind our scenario.
- **Consequence for our scenarios (hypothesis, not finding):** with ISP on, C4 is a state variable that the rule pulls back towards the target. A scenario that says "reduce C4 by x %" would be undone over time (speed set by tau), so it is **not a valid perturbation under ISP**. The handles that remain are rho (setpoint), K (our alpha), the input, and the PSP gains and time constants. Any ISP version of acetylcholine or nicotine would be a new hypothesis with no size from a source. Keep **k = 0** (009-answer) and label such a scenario "hypothesis, no source".
- Same logic for GABA (B) and glutamate (A) scenarios from 016: ISP can absorb part of a change in B through C4. The runs in 016 still show effects on rhythm and amplitude, which is consistent with "clamped mean rate, changed shape", but I have not verified that.

## What I would not conclude
- The band at alpha 0.9, rho 3.5 is a scan result in our model; none of the above validates it.
- No claim here about brains or conditions.

## Sources
- [Coronel-Oliveros 2026](https://doi.org/10.1371/journal.pcbi.1013463), full text (figures, supplement and references not seen).
- [Stasinski 2024](https://doi.org/10.1371/journal.pcbi.1012595), read in passages.
- Accessed through PubMed Central (PMC13183287 and PMC11637364) with the PubMed tool.
