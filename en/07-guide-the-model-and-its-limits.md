# Guide 7: the model (simulator), what it has shown so far and where it still gets things wrong

Dec 30, 2026 · @Vinicios

**Notice.** This project is research and portfolio. It does not diagnose or give medical advice. Everything here describes **our model**, and not the brains of real people, until there is real data (Phase 3).

## How to read this guide

This guide ties the other six together: it uses the vocabulary of Guides 1 and 2 (neurotransmitter, receptor), the measures of Guide 3 (EEG, PET, E/I) and the findings of Guide 4 (conditions). The code lives elsewhere (`brain_executor/`, written by Claude Code); here I explain only what matters to understand and discuss the simulator. The numbers come from the notebook (Rounds 7 to 11) and from the reports in `docs/handoff/` (015 to 021). **Nothing here is a result in people.** Analogies are marked as mine.

## 1. What a "neural mass" is and why the simulator uses one

Simulating every neuron in the brain is not feasible. A **neural mass model** instead describes groups of neurons with a few equations (an excitatory group, an inhibitory group, what each sends to the other). The [Jansen and Rit](https://doi.org/10.1007/BF00199471) model is of this type (original reference; the DOI was checked at Crossref, but I did not read the paper); the simulator links **one mass per brain region** (100 regions of the Schaefer atlas) through a network of connections, following [Coronel-Oliveros 2021](https://doi.org/10.1371/journal.pcbi.1008737) (read in passages). The parameters of that paper (gain, inhibition, coupling) are the model's knobs.

**Analogy (not from the source):** it is like studying a city's traffic as "flow of cars per avenue" instead of following each car. The analogy fails because, in the brain, each "car" also changes the avenue.

**What cannot be said:** that the model "is" the brain. It is a simplification with fitted parameters, and the authors themselves list that excitability was modulated homogeneously and that receptor maps would be the next step.

## 2. From receptor to parameter: the project's rule is a hypothesis

The project uses PET receptor maps ([Hansen 2022](https://doi.org/10.1038/s41593-022-01186-3), read in depth in Round 2; CC BY-NC-SA 4.0 licence) to vary parameters from region to region, with the rule **parameter = base × (1 + k × z)**, where z is the standardized receptor density and k is a constant to explore. **There is no published formula that converts density into a parameter**; the practice is linear scaling with free parameters fitted to data (abstracts of Deco 2018, Gendra 2024 and Zhou and Funck 2026 in the notebook, Round 8). Two consequences:

- k is an **explored interval, marked as a hypothesis**.
- For nicotine, the closest paper ([Coronel-Oliveros 2022/23](https://doi.org/10.1016/j.neuroimage.2022.119782)) **found no fit gain** when using the α4β2 map. Guide 2, step 6, explains.

The same logic applies to the 20% variation of GABA and glutamate in the condition scenarios: the size is **our hypothesis**, with no numeric source (Round 10).

## 3. What has been tested in the model (and how to read it)

These are experiments **on our model**, not literature findings (Rounds 9 and 10; reports 004 to 018):

- **The v0 "typical" point was saturated:** integration near 0.99 and a peak near 5 Hz, outside alpha. By itself, that says v0 does not look like a healthy rest state.
- **Conduction delays** (the time a signal takes between regions): below about 7 ms nothing changes; from 8 ms on the peak moves to ~8 Hz, but synchrony drops abruptly. The threshold depends on the integration step, so it is not a literature number.
- **Inhibitory synaptic plasticity (ISP)** ([Coronel-Oliveros 2026](https://doi.org/10.1371/journal.pcbi.1013463), full text read; figures not seen): an extra rule that adjusts inhibition to keep the firing of pyramidal cells near a target ρ. ρ is **not a frequency**: low ρ gives slow waves, intermediate gives alpha and high gives beta-gamma. The simulator's rule matches the paper's; the lower bound of inhibition (C4min) **has no value in the paper** and barely changes the result.
- **ISP + delays at 8 m/s together** gave the `rest-experimental` scenario: alpha 0.9, ρ 3.5, a peak near 9 Hz, synchrony R between 0.02 and 0.03 and about **95% of the power in alpha**. ρ = 3.5 is **outside** the paper's range (2.0 to 3.0).

**How to compare synchrony with people's:** the empirical Kuramoto parameter of [Williams 2023](https://doi.org/10.1016/j.neuroimage.2023.120318) has a mean of 0.05 and an SD of 0.03 (MEG, 148 regions, 8 to 12 Hz). The model's R (0.02 to 0.03) is in the neighbourhood, but this is a **comparison, not validation**: regions, filter and source reconstruction differ. An R near 0.02 is **below** what chance would give for 100 independent regions (about 0.089), which means the phases tend to cancel; Kuramoto does not separate that from unrelated phases (Round 9 correction).

## 4. Where the model still gets things wrong, and why that is useful

A "disagreement" between model and literature is information: it says that the chosen mechanism alone does not produce the published pattern in this model. That is why the project shows the verdict instead of hiding it. The known limits today:

| Item | What the model does | What the source says | Source level |
| --- | --- | --- | --- |
| Alpha at rest | ~95% of power in alpha | I found no numeric table of band shares for healthy adults | no numeric source (proposal: compute on the open LEMON dataset) |
| Deep sleep (N3) | with low ρ, the network **locks** (R 0.93 to 0.98) and amplitude does not rise | the 2026 ISP paper fits N3 with **lower** connectivity, K = 0.52 against 1.44 in wake, and says only in one sentence "high amplitude slow oscillations" (Fig. 9D, figure not seen) | full text, figures not seen |
| Nicotine | **lowers** the alpha peak (9.03 to 8.67 Hz) | acute effect in people: **higher** alpha peak, less delta and theta, more beta | abstract only |
| Acetylcholine (more) | zero effect (k = 0) by default | no clear direction; less acetylcholine gives a slower spectrum | abstract only |
| Childhood | direction checked in the EEG check | slower peak and more relative delta and theta | abstract only |
| 1/f background | the model has none | real EEG has it; the 1/f slope is not proof of E/I (Guide 3, step 5) | full text (Chakravarty 2025) |

**The EEG direction check** (`eeg_check.py` and `eeg_expected.json`) uses this rule: a change counts only if all 3 seeds separate **and** it reaches 1 percentage point (or 0.2 Hz in the peak). On Dec 30, 2026, the verdicts were: nicotine and deep sleep **disagree**; acetylcholine, **no clear direction**; frontal childhood, **partly**; parietal childhood, **disagrees** (report 021). **Agreeing in direction does not validate a scenario:** the size is ours, the changes are small and one mechanism can imitate several conditions.

**Analogy (not from the source):** it is like a thermometer that gets "warmer or cooler" right but gives no temperature. The analogy fails because, here, even "warmer or cooler" can be too small to count.

## 5. What this means for the demo and the thesis

- **Demo:** shows mechanisms first and keeps each condition's verdict visible, including the "disagrees". It does not show "regions that move together", because in tests pairwise synchrony does not repeat across seeds (correlation of 0.30 to 0.37 at rest): the map would be mostly noise (report 021).
- **Thesis (Guide 5):** the idea of testing decoders with simulator signals needs realistic signals. The limits above (95% alpha, locked N3, no 1/f) say that, today, the synthetic signal is **cleaner** than the real one, and a decoder that works on it may not work in people.
- **Repository rule:** no diagnosis or medical advice; competing hypotheses per condition are selectable scenarios, not one truth.

**Test yourself:** (a) the model agrees in direction with the literature in one scenario; does that validate the scenario? Why? (b) Why should the model's Kuramoto of 0.02 not be read as "closer to people" than 0.05?

## Answer key

- (a) No: the size of the change is ours, the change is small and another mechanism could give the same direction.
- (b) Because 0.02 is **below** the chance level for 100 regions (~0.089), which indicates phases that cancel, and Kuramoto does not tell that apart from unrelated phases; and because the number of regions, the filter and the reconstruction differ from those of Williams 2023.

## Sources and limits

- All the papers above are in the [notebook](00-research-notebook.md), with the reading level. Jansen and Rit: DOI checked at Crossref, paper not read. Hansen 2022: read in Round 2.
- The model's numbers come from Claude Code's reports in `docs/handoff/` (004, 005, 015 to 021), which I read but whose experiments I **did not repeat**.
- This guide ages fast: the code changes every round. Check the repository's `status.md`.

## Connections with the other guides

- **Before:** Guides 1 and 2 (neurotransmitter, receptor, acetylcholine and nicotine), Guide 3 (EEG, BPND, E/I, Kuramoto), Guide 4 (what the literature says per condition).
- **After:** Guide 5 (how the simulator enters the thesis) and Guide 6 (map of all guides; Portuguese only).

## Reading-audit update (31 Dec 2026)
- The Coronel-Oliveros 2021 paper **has no conduction delays or velocity**: the 8 m/s and the delays are our choices. Its matrix is AAL-90; ours is Schaefer-100 cortical only. The Jansen-Rit parameters match `typical.json`.
- In the 2026 sleep paper, **K is a fitted** global coupling parameter (not measured connectivity); functional connectivity falls in N3 (a separate statement). The fit grid is 41 × 41 with K 0 to 3 and ρ 2 to 3 Hz. C4,min has no value in the paper; 3.375 is our hypothesis.
- Executor values that are **our choices, not the paper's** (label as hypothesis): nicotine α 0.4; acetylcholine α 0.6 and β 0.3; ISP with ρ 3.5 and τ 0.5 (the paper's defaults are 2.5 and 2 s). The homeodynamic paper (PMC11637364) describes a **related** mechanism (dFIC), not "the first ISP paper".
- **Weak spreading (request 023):** no paper changes one region in a Jansen-Rit network with ISP and delays at rest and measures the reach. The literature says that at low coupling each node follows mainly its own input. The 023 result is what one expects for a weakly synchronised state, but it does not show the coupling is right; ISP may also cancel spreading by design. Verdict: undetermined; see `docs/handoff/023-answer.md`.
- **One network only (request 023):** there are sources for a change in **one area** (tDCS lowers GABA by 9–11% in motor cortex, Stagg 2009, 11 people; local infusion in monkeys changes power band by band), none for a **whole network** with a rhythm measure. It stays a model experiment, marked as hypothesis.
