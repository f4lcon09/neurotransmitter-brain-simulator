# Guide 3: how the brain is measured (PET, MRS, EEG) and what each number says

Dec 30, 2026

## 1. Why measuring the brain is always indirect

In Guides 1 and 2, numbers such as "17% higher" and words such as PET, MRS and EEG appeared. This guide explains where they come from. The central idea is simple: nobody can put a thermometer in every synapse of a living person, so each technique measures a **signal from outside** (a voltage on the scalp, radiation from a tracer, a response to a magnet) and then we **infer** what is happening inside. Between the signal and the inference there are assumptions, and almost every controversy the research notebook records lives there.

[OpenStax Psychology 3.4](https://openstax.org/books/psychology-2e/pages/3-4-the-brain-and-spinal-cord) summarizes what each imaging technique delivers and what it loses. A summary table of what the page says:

| Technique | What the page says it shows | Limits the page cites |
| --- | --- | --- |
| EEG | The brain's overall electrical activity, in frequency (waves per second) and amplitude (height), with millisecond precision | Does not say where the activity happens |
| PET | Where a radioactive tracer accumulates; a coarse map of active areas | Little detail, does not mark events precisely in time and exposes the brain to radiation |
| MRI | Structure, from the signal of hydrogen atoms in a strong magnetic field | The page lists no limits for MRI |
| fMRI | Changes in activity over time, through blood and oxygen flow | The page gives no resolution numbers |

The two techniques that appear most in your project, **MRS** and **receptor measurement by PET**, **are not** on that page: it does not cover magnetic resonance spectroscopy and only says that PET combined with tomography improves the image of receptor activity, without explaining how. Steps 3 and 4 explain both with the sources I have and say where the textbook base ends.

**Analogy (not from the source):** measuring the brain is like finding out what is going on at a party from the noise leaking through the wall: you hear the volume and the rhythm (EEG), you notice where the trash piles up at the door (PET) or you see the silhouette through the window (MRI), but nobody tells you each person's conversation. The analogy fails because here the techniques can be combined.

**What the page does not say:** it gives no number of electrodes, no spatial resolution of EEG and no temporal resolution of fMRI.

**Test yourself:** why can a study that measures EEG and one that measures PET give different answers about the same person without either being wrong?

## 2. EEG: the waves, what they are and what they do not say

EEG uses electrodes on the head to record the brain's overall electrical activity, without needing to know where it comes from ([OpenStax Psychology 3.4](https://openstax.org/books/psychology-2e/pages/3-4-the-brain-and-spinal-cord)). What comes out is a trace with **frequency** (how many waves per second, in hertz, Hz) and **amplitude** (the height of the wave). The timing precision is in milliseconds, which is why EEG is used in sleep research.

Waves are named by frequency. What the pages I opened support:

- **Beta:** wakefulness is dominated by beta waves, which have the highest frequency (13 to 30 Hz) and the lowest amplitude, and tend to vary more; this is what a [revision suggestion sent to OpenStax, on the errata page](https://openstax.org/errata/11360) says (a search passage; it is a suggestion, and not the published text of the book).
- **Alpha and theta:** light sleep (stage 1) is associated with alpha and theta waves, and the first alpha waves appear at the start of the stage (same source). Another textbook cites the alpha wave as typical of someone awake and relaxed, followed by theta on falling asleep ([OpenStax Fundamentals of Nursing 28.1](https://openstax.org/books/fundamentals-nursing/pages/28-1-concepts-of-sleep-and-rest), search passage).
- **Delta:** begins in a non-REM sleep cycle, together with spindles and K-complexes (same Nursing page).

In the textbook pages I opened, only the beta range (13 to 30 Hz) has a number. The simulator and the notebook use these ranges, which are **our choice** (a field convention, marked as such): delta 1 to 4 Hz, theta 4 to 8, alpha 8 to 13, beta 13 to 30, gamma 30 to 45 (some papers go up to 47.5, for example [Scientific Reports 2023](https://doi.org/10.1038/s41598-023-39700-7), which uses 1-4, 4-8, 8-13, 13-30, 30-47.5). For the thesis, cite the source of the range you use.

**Why EEG does not say where, nor which neurotransmitter:** it sums what many cells do at the same time, and the page says it gives no localization. The reading that a wave reflects "more excitation" or "more inhibition" is an inference, which step 5 discusses.

**Analogy (not from the source):** EEG is the sound of a stadium: you can hear whether the crowd is shouting or silent and at what rhythm, but you cannot know what each fan said. The analogy fails because the brain has waves of several frequencies at once, which does not happen in a stadium with a single chant.

**What the textbook pages do not say:** number of electrodes, the alpha, theta and delta ranges (covered above by papers and by project convention) and the physical origin of the signal (which cells generate it).

**Test yourself:** two people have the same pattern of waves at rest. What can and can you not conclude about their neurotransmitters?

## 3. PET: the tracer, the receptor and BPND

PET uses a **tracer**: a substance with a radioactive atom that the person drinks or receives in a vein. [OpenStax Chemistry 2e, 21.3](https://openstax.org/books/chemistry-2e/pages/21-3-radioactive-decay) says the positron-emitting isotope is produced in a cyclotron and attached to a substance that the part of the body being studied uses, and that the way the tissue uses this "labeled" compound shows how the organ works (search passage). The Anatomy textbook cites the best-known example: a small injection of radioactive glucose, the sugar cells use as energy ([OpenStax A&P 2e, 2.1](https://openstax.org/books/anatomy-and-physiology-2e/pages/2-1-elements-and-atoms-the-building-blocks-of-matter), search passage). In that use, PET maps **where the brain spends energy**.

The PET in your project is of another kind. Instead of glucose, the tracer is a molecule designed to attach to **one specific receptor**. In the Smart et al. 2019 study (Guide 2, step 5), the tracer [11C]ABP688 binds to mGlu5, and the resulting measure is **BPND**. According to the study's abstract, it is computed as fND × (Bavail / KD) using a reference region (the gray matter of the cerebellum). In words:

- **Bavail** is the amount of receptor available to the tracer (free, and not occupied by another molecule).
- **KD** is a measure of how firmly the tracer attaches (the lower, the firmer).
- **fND** is the fraction of the tracer that stays free in the tissue, not attached to anything specific.
- The **reference region** is an area without this receptor, which serves as a "baseline" to subtract the background (the abstract uses the cerebellum; that this presumes a cerebellum without mGlu5 is my own knowledge, which the abstract does not say).

According to the same Psychology page cited in step 1, PET is limited: it shows little detail, does not paint events with precision in time and exposes the brain to radiation. The textbook describes PET as a technique generally replaced by fMRI and still used, combined with tomography, in certain contexts, including images of receptor activity in research on schizophrenia.

**What BPND is not:** it is not the amount of neurotransmitter, nor how much of it is being released, nor what the person feels. It is a binding signal of a tracer, which depends on receptor, affinity and free fraction. If another molecule already occupies the receptor, the tracer finds less room, and BPND falls without the number of receptors having changed (this is what the notebook calls occupancy; the logic follows from the formula, but the sentence itself is not on a textbook page I read).

The Hansen 2022 atlas, in the research notebook, combines several PET tracers from 1,238 healthy people across 19 receptors and transporters, in 100 cortical regions, with values as z-scores (relative, and not absolute). This means that, in the atlas, "more" means "more than the other regions", and not "so many molecules per cubic millimeter".

**Analogy (not from the source):** receptor PET is like measuring how many spots of a parking lot are occupied by one type of marked car: you do not see who lives in the building, only how many spots that type of car found free. The analogy fails because the "car" still needs a GPS signal (the radiation) and because each tracer has its own affinity.

**What the sources do not say here:** how a tracer is designed, how it is validated that it measures only that receptor, and the radiation doses. I have no textbook page on receptor PET, only the Smart 2019 abstract and the general description of the textbooks.

**Test yourself:** two groups have a different BPND at the same receptor. Name three possible explanations that are not "one group has more receptors".

## 4. Resonance and MRS: what "GABA+" and "Glx" are

Magnetic resonance imaging (MRI) uses a strong magnetic field that makes the hydrogen atoms of cells move; when the field is switched off, they emit signals as they return, and tissues of different densities emit different signals, which the computer turns into an image ([OpenStax Psychology 3.4](https://openstax.org/books/psychology-2e/pages/3-4-the-brain-and-spinal-cord)). fMRI uses the same principle to follow changes in blood and oxygen flow over time.

**Magnetic resonance spectroscopy (MRS)** uses the same kind of signal, but instead of an image it returns **how much of certain molecules is in a block of brain** (the block is called a *voxel*, a "3D pixel"). This is my own general description; **no textbook I read explains MRS**, and the research notebook uses it from articles. What the notebook's articles say about the two most common labels, which is what matters for you to read the numbers:

- **"GABA+"** is not just GABA: the signal also includes macromolecules that appear at the same position in the spectrum (hence the "+").
- **"Glx"** adds glutamate and glutamine. Glutamine is a relative of glutamate that is not the neurotransmitter itself.
- These signals measure how much of each substance there is **in the whole block**, and not in a synapse. That the block includes what is inside and outside the cells is my own knowledge, which I need to anchor in a source.

A concrete example, from [Thomson et al. 2024](https://doi.org/10.1093/cercor/bhae046) (read in passages): in a region of the posterior parietal cortex, in 86 people (31 children, 22 adolescents and 33 adults), GABA+ and Glx fell steeply in childhood and then stayed stable, and GABA+ was related to recognition memory. The authors point to the use of adult-derived relaxation corrections and the fact that it was a single region as limits.

**Analogy (not from the source):** MRS is like weighing the contents of a moving truck: you know how many books, chairs and boxes came in total, but you do not know what is in use. The analogy fails because the "truck" includes what is inside and outside the cells, and some boxes carry the same label (like the "+" of GABA+).

**What the sources do not say here:** how MRS works physically, what the typical size of the block is, how long an exam takes. If the thesis needs it, a medical physics textbook page on MRS has to be found.

**Test yourself:** a study says "more Glx in group X". Why does this not mean "more glutamate being released", and what care would you take before comparing with another study that measured only GABA+?

## 5. E/I and the 1/f slope: contested indicators

Guide 1 (step 6) defined E/I as the balance between excitation (glutamate) and inhibition (GABA) of a region. Since nobody measures this directly in a living person, the field uses two substitutes. What follows comes from the research notebook (articles read by abstract or in passages, with the reading levels marked there), and **not** from a textbook:

**Substitute 1: the GABA/glutamate ratio by MRS.** Steel et al. 2020 (R = 0.52, n = 220, 19 sites) and Rideaux et al. 2022 (7 tesla, n = 193) show that the static ratio is disputed. Rideaux and colleagues did not find a common GABA+/Glx ratio in the prefrontal cortex, but found a common GABA+/glutamate ratio in the prefrontal and occipital cortices, and conclude that GABA+ and glutamate measure E/I better than Glx. As in step 4, what is measured is the sum of the block, and not the synapse.

**Substitute 2: the 1/f slope of EEG.** The power spectrum is a graph of how much power there is at each EEG frequency (step 2). It falls with frequency, like a ramp, and the **aperiodic slope** is the slope of that ramp, with the wave part (alpha, beta) removed. Gao et al. 2017 proposed this slope as an indicator of E/I. Chakravarty et al. 2025 state that it is not a reliable predictor, and the state of wakefulness confounds the measure (the example of sleep or drowsiness is mine, to illustrate what "vigilance" means).

**What this means for the simulator:** the project should not present E/I as a value measured per person, but as a parameter of the model, with uncertainty. This is a project decision of mine, for you to accept or change.

One term from the notebook that appears alongside: **gain**. In a model, it is how much the output of a group of neurons responds to an input. Since the Jansen-Rit model with neuromodulation (Coronel-Oliveros 2021) uses an excitatory and an inhibitory gain, those are what the simulator intends to "turn the knob" on to represent a receptor that is more or less present. This link between receptor and gain is a modeling hypothesis of the notebook, and not a measured fact.

**Analogy (not from the source):** the 1/f slope is like the fall of a radio's volume from bass to treble: you can measure how fast the volume falls, and some researchers use this as a clue to the balance of excitation and inhibition. The analogy fails because the radio does not change volume when the listener dozes off, and EEG does.

**What the sources do not say here:** how MRS and EEG compare in the same person, and which of the two indicators holds up better. The numbers above came from the notebook, where the reading level of each article is marked; check them there before citing.

**Test yourself:** a news story says "the brain of autistic people has an E/I imbalance" and cites a 1/f slope. What three questions would you ask before accepting it?

## Comprehension test and answer key

- Answer key for steps 1 to 3
  - **Step 1:** EEG and PET measure different things (electrical waves and binding of a tracer), with different resolutions, and each requires a different inference, so distinct answers are not a contradiction.
  - **Step 2:** with the same pattern of waves at rest, you cannot conclude which neurotransmitter or receptor is behind it; only that the sum of electrical activity is similar.
  - **Step 3:** a different BPND can come from more receptors, from a tracer that attaches with another firmness (affinity) or from another free fraction of the tracer; also from receptors occupied by another molecule.
- Answer key for steps 4 and 5
  - **Step 4:** Glx adds glutamate and glutamine, and measures the whole block, not the release; before comparing, check whether the two studies measured the same thing (GABA+, and not pure GABA) and the same region.
  - **Step 5:** possible questions: what is the sample and the age? Was the slope measured awake and at rest? What supports the bridge between slope and E/I, given that a 2025 review says it is not a reliable predictor?

## Glossary, sources and limits

| Term | What it is | Step |
| --- | --- | --- |
| Tracer | Substance with a radioactive atom that shows where something accumulates | 3 |
| BPND | Binding signal of the tracer: depends on available receptor, affinity and free fraction | 3 |
| Affinity (KD) | How firmly the tracer attaches to the receptor | 3 |
| Reference region | Area used as a baseline in the PET measure | 3 |
| z-score | Relative value: how many deviations above or below the mean | 3 |
| MRS | Measure of how much of certain molecules there is in a block of brain | 4 |
| Voxel | The measured block, a "3D pixel" | 4 |
| GABA+ | GABA signal that includes macromolecules | 4 |
| Glx | Sum of glutamate and glutamine | 4 |
| Frequency and amplitude | Waves per second and height of the wave | 2 |
| Power spectrum | Graph of EEG power at each frequency | 5 |
| Aperiodic (1/f) slope | Slope of the fall in power with frequency | 5 |
| E/I | Balance between excitation and inhibition | 5 |
| Gain | How much the output of a group responds to an input, in a model | 5 |

Textbooks (read as a summary of the text returned by my page reader; check exact numbers in the book):

- [OpenStax Psychology 2e, 3.4](https://openstax.org/books/psychology-2e/pages/3-4-the-brain-and-spinal-cord) (opened and read)
- Search passages, pages not opened: [Chemistry 2e, 21.3](https://openstax.org/books/chemistry-2e/pages/21-3-radioactive-decay), [A&P 2e, 2.1](https://openstax.org/books/anatomy-and-physiology-2e/pages/2-1-elements-and-atoms-the-building-blocks-of-matter), [Fundamentals of Nursing 28.1](https://openstax.org/books/fundamentals-nursing/pages/28-1-concepts-of-sleep-and-rest) and a [revision suggestion (errata)](https://openstax.org/errata/11360)

Articles: [Smart et al. 2019](https://doi.org/10.1007/s00259-018-4252-4) (abstract only) and [Thomson et al. 2024](https://doi.org/10.1093/cercor/bhae046) (read in passages). Steel 2020, Rideaux 2022, Gao 2017, Chakravarty 2025, Hansen 2022 and Coronel-Oliveros 2021 come in through the notebook; the full references and the reading level of each are there.

Limits:

- No textbook I read explains MRS or receptor PET; the guide says where it uses the notebook instead of a textbook.
- The project's Hz ranges for alpha, theta and delta are our convention (see step 2, updated); cite the source of the range you use.
- The analogies are mine; do not cite them.
- I am not a lay reader: mark where you get stuck.

## Round 11 update (2026-12-30): absolute or relative power?

When reading EEG studies, check whether power is **absolute** (how much energy each band has) or **relative** (what share of the total each band takes). They can tell different stories: in bipolar disorder, for example, most studies measure absolute power and see increases in several bands at once ([Su 2024](https://doi.org/10.3389/fnins.2024.1424666)); that does not say which share rises. In childhood, total power falls with age and the alpha peak gets faster. And the model has no 1/f background like real EEG, so its shares are not the same measure as those of people.

## Update of Rounds 8 to 11: how the model is measured with these same tools

The simulator (Guide 7) produces an EEG-like signal and is checked with two measures from this guide: the **relative share of each band** and the **peak** (the frequency with the most power). Two cautions that come from what you read above:

- Real EEG has a 1/f "background" (step 5); the model does **not**. The model's shares are therefore not the same measure as those of people, and the project does not use the 1/f slope as proof of E/I balance.
- In the literature on **synchrony between regions**, one measure used is the Kuramoto order parameter, which runs from 0 (phases unrelated or cancelling) to 1 (equal phases). [Williams 2023](https://doi.org/10.1016/j.neuroimage.2023.120318) (open text, read in passages) reports, in MEG of 75 people, 148 regions and alpha 8 to 12 Hz, a mean of 0.05 and a standard deviation of 0.03. It is a **comparison** number, not a target: the number of regions, the filter and the source reconstruction differ from ours. For N independent phases, chance gives about 0.886/√N (0.089 with 100 regions); a value below that means the phases tend to cancel, and the Kuramoto measure does not tell that apart from unrelated phases.
