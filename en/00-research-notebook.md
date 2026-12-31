# Research notebook: neurotransmitter simulator

Dec 30, 2026

## Goal and phases

The project is a neurotransmitter simulator and analyzer for the GitHub portfolio, with two layers: a research core with depth and explicit uncertainty, and a simple teaching layer to present in schools and universities. The central teaching idea is to show how the brain reacts to its own inner universe, which prepares the future connection with brain-wave readers.

| Phase | What it delivers | Status |
| --- | --- | --- |
| 1. Research | Literature review, the brain executor code and an HTML demo | In progress (6 research rounds and 5 deepening guides done; open gaps listed further below) |
| 2. Simulation with external data | Executor running against public data | Not started |
| 3. Neural reader | The author's own signals compared with the simulations | Not started (the most expensive) |

Conditions of interest: autism, Down syndrome, bipolar disorder, borderline, and the typical brain, with differences between men and women across life stages.

## How the brain is built and how activity becomes sensation

This chapter goes from tissue to experience, in six rungs. Rungs 1 to 4 have well-established consensus in open neuroscience textbooks, which are linked; rung 5 is where science still disagrees, and I mark that. The project's simulator works on rungs 2 to 4 (populations of neurons, receptors and the resulting electrical signal), and not on rung 5 (the feeling itself).

### Rung 1: what the brain is made of

The tissue is made of two large groups of cells. **Neurons** process and transmit signals; the NIH speaks of about 100 billion in the human brain, with many more glia ([NIH Catalyst](https://irp.nih.gov/catalyst/22/3/the-other-brain)). **Glia** do not take direct part in the electrical signaling between neurons, but they support that signaling and help define synaptic contacts ([Purves, Neuroscience, 2nd ed.](https://www.ncbi.nlm.nih.gov/books/NBK10869/)). In the central nervous system there are three types:

| Cell | What it does | Source |
| --- | --- | --- |
| Astrocyte | Helps maintain the blood-brain barrier and produces trophic factors (molecules that sustain cells) | [Intro. to Neuroscience, MSU](https://openbooks.lib.msu.edu/introneuroscience1/chapter/cells-of-the-nervous-system-glia/) |
| Oligodendrocyte | Wraps axons in myelin, which speeds up signal conduction; a single oligodendrocyte can myelinate up to 50 axon segments | [Intro. to Neuroscience, MSU](https://openbooks.lib.msu.edu/introneuroscience1/chapter/cells-of-the-nervous-system-glia/) |
| Microglia | The brain's immune cell; removes debris and takes part in synapse pruning; estimated at 10 to 15% of the brain's cells | [Univ. of Oregon](https://opentext.uoregon.edu/neurobiology/chapter/cells-of-the-nervous-system-glia/); [QBI, Univ. of Queensland](https://qbi.uq.edu.au/node/2175) |

White matter takes its name from the myelin that wraps the axons; it is where the long-distance "roads" between regions are ([QBI](https://qbi.uq.edu.au/node/2175)). Gray matter concentrates the cell bodies and synapses, which is where most of the processing takes place. This last sentence is my own general knowledge, with no source cited yet.

### Rung 2: the synapse, where chemistry becomes signal

Almost all communication between neurons is chemical. What the page of [Purves, 2nd ed., ch. 6](https://www.ncbi.nlm.nih.gov/books/NBK10795/) that I opened shows is only this: the total number of neurotransmitters is not known, but it is over 100, and they fall into two categories, small-molecule ones, which mediate fast actions, and neuropeptides, which modulate slower and more continuous functions. The synapse cycle is my own general knowledge, with no source cited yet: synthesis and packaging into vesicles, calcium-dependent release, binding to receptors of the next neuron and fast removal.

The neurotransmitter has no effect of its own: the effect depends on the receptor. The items below are my own general knowledge, with no textbook passage cited yet (the Purves pages I opened only showed section titles): glutamate is the brain's main excitatory transmitter, and GABA (and glycine) the main inhibitory ones; dopamine, serotonin and norepinephrine, the biogenic amines, act more as modulators. There are two families of receptor: those in which the receptor itself is an ion channel (fast, like AMPA and NMDA for glutamate) and those in which receptor and channel are separate molecules linked by a cascade inside the cell (slow, modulatory, like the mGlu5 of the Smart study).

The effect on each receiving neuron is a postsynaptic potential, excitatory or inhibitory, and these potentials add up. This is my own general knowledge, with no source cited yet, and I did not open any Purves page on the subject: the excitatory one brings the neuron closer to firing, the inhibitory one pushes it away, and, if the sum passes a threshold, it fires an action potential that travels along the axon.

### Rung 3: circuits and populations

A single neuron says almost nothing; what matters is the pattern of a population of connected excitatory and inhibitory neurons. This is the level the neural mass model (Jansen-Rit) represents, and it is the level at which the signal that EEG records is born. The balance between excitation and inhibition (E/I) is the circuit property the project wants to modulate.

### Rung 4: regions and the body

Feeling does not come from one region. An open behavioral neuroscience textbook lists several contributors to emotional states ([OpenStax, Introduction to Behavioral Neuroscience, ch. 13.3](https://openstax.org/books/introduction-behavioral-neuroscience/pages/13-3-what-is-the-contribution-of-brain-structures-in-emotional-states)):

| Structure | What the textbook says it does |
| --- | --- |
| Thalamus | Receives signals from the body (interoception) and from the outside world (exteroception) and relays them to the hypothalamus and amygdala |
| Hypothalamus | Coordinates the body's and psychological responses to the environment's demands, maintaining homeostasis |
| Amygdala | Forms associations between neutral stimuli and emotionally important events; described as necessary for fear |
| Anterior cingulate cortex | Monitors internal physiology (heartbeat, breathing), gives conceptual meaning to bodily sensations and assigns value to possible actions |
| Orbitofrontal cortex | Evaluates the relevance of a stimulus to goals and assigns emotional labels from past outcomes |
| Insula | Produces the awareness of feelings and emotions; integrates signals from the body and the environment |

Interoception is the monitoring of the body's internal conditions, in contrast to exteroception, the perception of the external environment; both contribute to emotion (same source). This explains why feelings have a bodily component (heart, breathing, stomach): the brain is reading its own body.

### Rung 5: where science still disagrees

The classical idea of a "limbic system" as the center of emotions does not hold up, according to [LeDoux, "Evolution of human emotion: a view through fear"](https://pmc.ncbi.nlm.nih.gov/articles/PMC3600914): the amygdala has several nuclei with different functions, and research has shifted toward specific circuits, such as defense circuits. LeDoux separates two projects: mapping circuits that deal with survival challenges, which can be studied with behavior, and understanding the subjective feeling, which he considers hard to measure in animals and more accessible in humans, where the prefrontal cortex and language influence the experience. In plain words: science explains the path of the signal and the circuits well, and still does not explain why this processing is lived as a feeling. For this reason the project describes activity and signals, and does not promise to "read emotions".

### Rung 6: bridge to your project and the thesis

The executor simulates rung 3 with parameters from rung 2 (receptors) and generates a signal comparable to that of EEG. An AI decoder works along the reverse path: it reads the signal and estimates what the circuit is doing. In the most advanced systems, this signal comes from electrodes inside the motor cortex, and what is decoded is intention of movement or speech, not feeling; the section on AI and brain interfaces further below shows the numbers.

## Fundamentals for reading the rest

This section explains, without simplifying, the vocabulary and methods the summaries below use. The general definitions are neuroscience textbook knowledge; Guides 1 to 3 anchor them in open textbooks (OpenStax) where there was a page, and mGlu5, MRS and the Hz ranges of EEG waves still have no textbook page. The numbers come from the articles read and have links.

### From emotion to chemistry

A neuron communicates with another at a synapse: the first releases a substance, the neurotransmitter, which binds to proteins on the surface of the second, the receptors. The same substance changes its effect depending on the receptor and the region: glutamate excites, GABA inhibits, and dopamine and serotonin modulate. To modulate means to adjust how much a circuit responds, without being the signal itself. This is exactly what the gain parameters of the neural mass model do, and that is why the simulator uses neuromodulators as controls.

Feelings do not map one to one onto a substance. Oxytocin, for example, is a neuropeptide (a short chain of amino acids): it acts more slowly and diffusely than glutamate and GABA, and its effect depends on social context, region and person. Serotonin is not "the happiness hormone" nor dopamine "the reward one" in a simple sense; each acts through several types of receptor, in different regions, with effects that can oppose each other. That is why the executor works with receptors per region, not with one substance per emotion.

Oxytocin is not in the [Hansen 2022](https://doi.org/10.1038/s41593-022-01186-3) atlas: it covers 19 receptors and transporters in nine systems (dopamine, norepinephrine, serotonin, acetylcholine, glutamate, GABA, histamine, cannabinoid and opioid). So the simulator does not model it today. I did not find a validated PET tracer for the oxytocin receptor in humans (a limit of my search, and not proof that none exists; see Guide 2); this defines whether it enters as an extension or stays only as theoretical context.

### Types of receptor and transporter

| Term | What it is | Why it matters here |
| --- | --- | --- |
| Ionotropic receptor | Channel that opens when the transmitter binds; effect in milliseconds. GABA-A is an example | It gives the fast dynamics of excitation and inhibition in the model |
| Metabotropic receptor | Does not open a channel; triggers a cascade inside the cell (second messenger), slower and modulatory. mGlu5 and 5-HT1A are examples | Adjusts the circuit's response, does not switch it on and off |
| Transporter | Protein that takes the transmitter back up from the synapse. The serotonin transporter (SERT) is the target of SSRI-type antidepressants | Measures the tone of the system; changes with age and condition |
| Autoreceptor | Receptor on the neuron that releases the transmitter and brakes that release | 5-HT1A works this way in part; the Sublette 2026 abstract mentions it |

### How each piece of data is measured, and what it does not say

| Method | What it measures | What it does not measure | Resolution |
| --- | --- | --- | --- |
| PET | A radioactive tracer binds to a specific receptor or transporter; the image shows how much of the target is available | How much transmitter is released, and what the person feels | Millimeters; minutes |
| MRS (magnetic resonance spectroscopy) | Concentration of substances in a block of tissue (the voxel in [Tan 2014](https://doi.org/10.1186/1866-1955-6-42) was 20 × 20 × 15 mm, 6 mL) | Whether the substance is in the synapse or inside the cell, nor the activity | Centimeters; minutes |
| EEG | Electrical potential on the scalp, coming from millions of synchronized neurons | Neurotransmitter directly; deep sources are hard to see | Centimeters; milliseconds |

GABA measured by common MRS is called GABA+, because it includes macromolecules that appear in the same signal ([Salsano 2025](https://doi.org/10.1016/j.neuroimage.2025.121635)). Glx is the sum of glutamate and glutamine, which common MRS does not separate well. The E/I ratio (excitation over inhibition) computed from them is a convention, not the direct measure of synaptic balance.

### Reading "mGlu5 is 17% higher in men"

The study of [Smart 2019](https://doi.org/10.1007/s00259-018-4252-4) used the tracer ABP688, which binds to the mGlu5 receptor, the metabotropic glutamate receptor type 5. The measure is the binding potential (BPND), defined as the free fraction of the tracer in the tissue times the amount of available receptors divided by the tracer's affinity, and computed relative to the cerebellum, which serves as the reference region. In 74 healthy young people (25 men, 49 women), the mean whole-brain BPND was 17% higher in men.

What this says: the tracer signal, normalized by the cerebellum, is higher in men. What it does not say: that men have 17% more glutamate, that they feel something different, or that the effect is the same at other ages. A higher BPND can come from more available receptors, from another affinity or from less occupancy by the brain's own glutamate; PET alone does not separate these causes. The authors also say this may be a source of variability in studies with this tracer, and that there was no relation to the phase of the menstrual cycle.

### Aperiodic, E/I and neural mass model

The EEG power spectrum has two components: oscillation peaks (alpha, theta and others) and a background that falls with frequency, called the aperiodic or 1/f component. The slope of this fall was proposed as an index of the balance between excitation and inhibition ([Gao 2017](https://doi.org/10.1016/j.neuroimage.2017.06.078)), but [Chakravarty 2025](https://doi.org/10.1038/s42003-025-09315-x) showed in simulation that it is not a reliable predictor of that balance.

A neural mass model does not simulate neurons one by one: it represents populations (pyramidal cells, excitatory and inhibitory interneurons) by differential equations and generates an EEG-like signal. The Jansen-Rit model is a classic neural mass model (the phrase "the most used" is not in the Coronel-Oliveros text and was removed); its excitatory and inhibitory gains are the knobs that [Coronel-Oliveros 2021](https://doi.org/10.1371/journal.pcbi.1008737) links to neuromodulation.

### Statistics that appear in the abstracts

Cohen's d measures the difference between two groups in units of standard deviation; by convention, 0.2 is small, 0.5 medium and 0.8 large. The lower Glu in older people has d = -0.82 ([Roalf 2020](https://doi.org/10.1016/j.neurobiolaging.2020.07.015)): the difference is large, but it is a group mean and says nothing about one person. The z-score of the Hansen atlas says how far a region is above or below the mean of the map itself, so it compares regions with each other and does not give an absolute concentration. The p-value says how rare the data would be if there were no difference, and depends heavily on the sample size, which is why the abstracts always carry the n.

## AI, brain interfaces and prostheses (the axis of the thesis)

The most advanced systems today read the activity of tens to hundreds of neurons in the motor cortex and convert it, with machine learning, into text, voice or movement; all the results below come from one participant per study, and none decodes feeling. This section is the first round of the thesis axis; the papers were read with the same criterion as the other sections (open full text, read in passages: abstract, participant, main results and limitations).

### What has already been demonstrated in humans

| Study | What was done | Main result | Stated limit |
| --- | --- | --- | --- |
| [Willett 2023](https://doi.org/10.1038/s41586-023-06377-x) | Four microelectrode arrays (two in area 6v, the ventral premotor cortex, and two in area 44, part of Broca's area) in a person with ALS who cannot speak intelligibly; the neural firing of attempted speech becomes text | Word error rate of 9.1% with a 50-word vocabulary and 23.8% with 125 thousand; 62 words per minute, 3.4 times the previous record (natural speech is about 160) | One participant; with a large vocabulary, still an error on almost a quarter of the words |
| [Card 2024](https://doi.org/10.1056/NEJMoa2314132) | 256 intracortical electrodes in the left precentral gyrus of a 45-year-old man with ALS; text read aloud in a synthesized voice similar to his voice before the disease | 99.6% accuracy (50 words) on the first day, after 30 minutes of data; 90.2% with 125 thousand words on the second day; 97.5% in free conversation over more than 248 hours across 8.4 months | One participant; case study |
| [Wairagkar 2025](https://doi.org/10.1038/s41586-025-09127-3) | 256 microelectrodes in the ventral precentral gyrus; the voice is synthesized instantly, with closed-loop audio feedback, and the participant modulates intonation and sings short melodies | Lay listeners transcribed the synthesized voice with a median word error rate of 43.75%, versus 96.43% for the participant's residual dysarthric speech | One participant with ALS who still vocalized in a limited way |

The through-line for the thesis: in all of them, the signal is the firing activity of neurons of the motor cortex, and AI translates that pattern into language. Willett also reports two neural facts that explain why it works: the tuning for the speech articulators is mixed in space, so a small region of cortex is enough, and the detailed representation of phonemes persists years after paralysis.

### Neuralink: what the company reported and what is not yet reviewed literature

What I follow below is a company announcement and press, not a peer-reviewed article, so it serves as context and not as evidence in the thesis until I find the primary publications.

- Reuters reported that Neuralink had 21 participants enrolled in trials worldwide, up from 12 in September, and that the implant has been tested in people with spinal cord injury, who use it for a cursor, games and browsing ([Reuters via Yahoo](https://www.yahoo.com/news/articles/elon-musks-neuralink-says-21-183038116.html)).
- The company says some participants went past 10 bits per second, compared with 8 to 10 bits per second for a mouse in people without motor limitation, and that it opened a speech trial called VOICE ([press summary](https://mezha.ua/en/news/neuralink-telepathy-2-years-of-tests-308110/)).
- After the first surgeries there were changes to the implant and the procedure to reduce signal loss from displacement of the electrode threads ([same summary](https://mezha.ua/en/news/neuralink-telepathy-2-years-of-tests-308110/amp/)); the medical press describes that the team compensated for part of this by changing the signal processing algorithms, which shows the difficulty of keeping stable recordings for a long time ([MDLinx](https://www.mdlinx.com/article/new-neuro-tech-lets-patients-type-talk-and-game-with-only-their-thoughts-early-trial-results-and/2EXSH3FUkrYWGBa5e9vspP)).
- In the United Kingdom, seven patients were operated on between October and December 2025 in the GB-PRIME study, to evaluate safety and function ([UCLH](https://www.uclh.nhs.uk/news/seven-gb-prime-patients-now-participating-neuralink-trial)).

To compare with academia: the speech systems above use the same type of signal, motor cortex firing through microelectrode arrays, and have articles with measured error rates. Next step for the thesis: find what Neuralink published in a journal or technical document and compare metrics in the same unit.

### AI for brain dysfunctions, beyond prostheses

The review of [Oganesian 2024](https://doi.org/10.1038/s44222-024-00177-2) deals with interfaces for neuropsychiatric disorders: the idea is to decode the state of symptoms from brain activity and use it as feedback to personalize, in a closed loop, deep brain stimulation, because the response to treatment varies greatly between people and over time. The review discusses neural biomarkers, choice of stimulation site and closed-loop strategies, and points to the limit that many devices do not record the whole network, which makes biomarkers hard to find. The review of [Merk 2022](https://doi.org/10.1016/j.expneurol.2022.113993) is on machine learning to decode brain states in adaptive deep brain stimulation: it covers signal feature extraction, common models and good training and testing practices so that the result generalizes in the clinic, and lists four ingredients for reaching practice: multidisciplinary teams, public databases, open algorithms and international collaboration.

### Where the simulator comes in (my proposal)

A decoder needs data with known ground truth to be tested, and invasive human data are rare and expensive. A neurochemical simulator that generates synthetic signals with controlled parameters (for example, more or less inhibition) would allow testing whether a decoder can recover that parameter and how much noise it tolerates. This is a working hypothesis, not a result; what needs to be checked is whether the synthetic signals of a neural mass model are realistic enough for this test, and the literature below helps delimit that.

Read in passages on 31/12 (see Guide 5): [Livezey 2020](https://doi.org/10.1093/bib/bbaa355) (deep learning for neural decoding across several architectures and modalities) and [Guetschel 2024](https://doi.org/10.1088/1741-2552/ad8962) (deep representation learning in BCI). Reading in full text remains a gap.

## Findings so far

The normative base and the models exist; validation by EEG is the weak point. The [Hansen 2022](https://doi.org/10.1038/s41593-022-01186-3) atlas gathers PET from 1,238 healthy people across 19 receptors and transporters, in 100 cortical regions, with relative densities (z-score), not absolute. It does not separate age or sex and covers only cortex. This defines what the executor can claim: a relative pattern between regions.

The neuromodulation mold comes from [Coronel-Oliveros 2021](https://doi.org/10.1371/journal.pcbi.1008737): Jansen-Rit in 90 regions with excitatory gain α, inhibitory gain β and slope r0; the inhibitory gain changes integration and segregation. Two knobs and a visible result serve as the base for the teaching layer. [Shine 2021](https://doi.org/10.1038/s41593-021-00824-6) (not read in full) gives the theoretical mapping and has a published correction that I have not yet opened.

The aperiodic slope of EEG was proposed as an index of excitation/inhibition by [Gao 2017](https://doi.org/10.1016/j.neuroimage.2017.06.078) (bioRxiv 2016 preprint, read in passages; proposes, by simulation and with published rat and macaque data, that the 30 to 50 Hz slope estimates E/I; propofol made the spectrum steeper; validated in LFP/ECoG, not scalp EEG). [Chakravarty 2025](https://doi.org/10.1038/s42003-025-09315-x) tested it in simulated networks and concluded that it is not a reliable predictor of E/I. [Martínez-Cañada 2023](https://doi.org/10.1002/dad2.12477) shows the alternative: calibrating a network model against the slopes, which is model-dependent inference. The slope also changes with the state of vigilance ([Østergaard 2024](https://doi.org/10.1371/journal.pone.0301406), not read in full). Decision: the executor does not treat the slope as the truth of E/I.

## Conditions

No condition has a consolidated chemical signature; the executor should carry competing, marked hypotheses, not a single value.

| Condition | What the literature shows | Source |
| --- | --- | --- |
| Autism | Lower GABA and NAA by MRS, more marked in children and limbic regions; Glu/Glx: Thomson 2024 finds no overall difference and Du 2023 (abstract only) finds region-specific changes in both directions (see Round 12). Round 5: at 7 T, 33 adults with autism and 52 controls, higher glutamine in the thalamus and right temporoparietal junction, with no effect on the Glu/GABA ratio (Kubota 2025) | [Thomson 2024](https://doi.org/10.1016/j.neubiorev.2024.105728); [Du 2023](https://doi.org/10.1038/s41380-023-02079-y) (not read in full) |
| Down syndrome | In human EEG of young children, lower aperiodic slope (n=29); in mice, a hypothesis of GABAergic excess inhibition. The two point in opposite directions if the slope indexed E/I. Round 5: no GABA PET or MRS in humans found; hippocampal Glx MRS with no difference (Tan 2014, 46 versus 39); a phase II trial with basmisanil reached the target on EEG, but with no benefit on the primary outcome (Goeldner 2022) | [Geiger 2024](https://doi.org/10.1016/j.nbd.2024.106643); [Zorrilla de San Martín 2018](https://doi.org/10.1016/j.freeradbiomed.2017.10.002) (not read in full) |
| Bipolar disorder | Elevated Glx and glutamine in MRS studies; evidence on aperiodic EEG too limited for a synthesis. Round 5: mixed dopamine (Ashok 2017: D2/3 in mania inconsistent, DAT in bipolar depression conflicting); lower striatal PDE10A in bipolar I (Sano 2024, 25 versus 27, without separating by mood) | [Zhang 2026](https://doi.org/10.1016/j.ajp.2026.105238) (not read in full); [Le 2026](https://doi.org/10.1111/pcn.70143) (not read in full) |
| Borderline | No clear signature; high 5-HT1A seems linked to mood; higher frontolimbic mGlu5 in 18 patients (preliminary) | [Sublette 2026](https://doi.org/10.1016/j.jpsychires.2026.05.028); [Davis 2025](https://doi.org/10.1016/j.bpsc.2024.11.014) (Davis: open text, read in passages; Sublette: abstract only) |

### Readings of this round (open text, read in passages, except where indicated)

**Down syndrome.** [Tan 2014](https://doi.org/10.1186/1866-1955-6-42) measured hippocampal glutamate-glutamine (Glx) by MRS in 46 adults with Down syndrome (35 without dementia, 11 with) and 39 controls, and found no difference; the authors calculate that 6,257 participants would be needed for 80% power to detect one. [Goeldner 2022](https://doi.org/10.1186/s11689-022-09418-0) tested, in a phase II trial, a negative modulator of the GABA-A α5 receptor (basmisanil) in people with Down syndrome: the EEG showed target engagement (more power near 4 Hz, less near 20 Hz), but the response on the primary outcome was similar between placebo (29%), low dose (20%) and high dose (25%), with no difference on the secondary outcomes. Reading for the executor: the excess-inhibition hypothesis did not turn into clinical benefit, and the human EEG of [Geiger 2024](https://doi.org/10.1016/j.nbd.2024.106643) points the other way; both hypotheses stay marked, neither as truth.

**Borderline, PET.** [Davis 2025](https://doi.org/10.1016/j.bpsc.2024.11.014) compared 18 people with borderline, 18 healthy and 18 with major depression, matched (the matching criteria are not in what I have): frontolimbic mGlu5 availability was 18.4% higher than in the healthy (d = 0.84) and 15.2% higher than in depression (d = 0.69). The authors call the result preliminary because of the sample. [Sublette 2026](https://doi.org/10.1016/j.jpsychires.2026.05.028) (only the abstract was available) compared 21 people with a mood disorder and borderline, 63 with a mood disorder without borderline and 27 healthy: binding to the 5-HT1A receptor was higher in the mood disorder group, attributed to the mood disorder and not to borderline.

**Borderline, EEG.** [Deiber 2023](https://doi.org/10.1007/s10548-023-01005-3) recorded high-density EEG in 16 people with borderline and 16 controls: similar global power, with lower relative alpha and higher delta at parietal electrodes (exploratory analysis) and altered microstates; the patient sample was almost all female. The review of [Chmiel 2025](https://doi.org/10.3390/ijms26178230), with 24 studies (published 1998 to 2023), points to a pattern of chronic hyperarousal (reduced alpha power and more slow-wave activity) and difficulty shifting between vigilance states, with variable frontal asymmetry and much heterogeneity of methods (full text, read in passages). The narrative review of [Giannoulis 2025](https://doi.org/10.3390/biomedicines13071783), with 112 studies, sees precuneus hyperconnectivity as the most stable pattern and points to divergence between studies on dopamine.

**Bipolar disorder, PET.** [Sano 2024](https://doi.org/10.1038/s41398-024-03107-3) used PET with a ligand of phosphodiesterase 10A (PDE10A), an enzyme linked to dopamine signaling, in 25 people with bipolar I and 27 controls: striatal availability was lower in the executive (P = 0.005) and sensorimotor (P = 0.017) subregions, and lower executive availability was associated with more mood episodes (r = -0.546). The authors could not separate by mood state. The search for dopamine receptor PET in bipolar disorder returned only reviews and one dopamine transporter study ([Anand 2011](https://doi.org/10.1111/j.1399-5618.2011.00936.x), not opened); there is still no D2 receptor value to use in the model.

## Sex and life stages

There are sex and age differences in several systems, but each study covers one receptor, one region and one age range; there is no single atlas by sex and age. The executor should treat sex and age as modulators with uncertainty, not as two fixed profiles.

| System | What the study shows | Sample | Reading |
| --- | --- | --- | --- |
| mGlu5 (PET) | 17% higher binding in men (prefrontal p<0.01, striatum p<0.001, hippocampus p<0.05); no relation to menstrual phase. [Smart 2019](https://doi.org/10.1007/s00259-018-4252-4) | 74 healthy young people (25 men, 49 women, 20 ± 3 years) | abstract only (an earlier version of this notebook said open text, which was not confirmed) |
| Cortical GABA by MRS (frontal voxel when available, another cortical voxel otherwise; a frontal-only model is similar) | Rises fast early in life, plateau from adolescence to middle age, gradual decline from about 40 years; 8 datasets, all cross-sectional, only 3 with older participants. Round 5: in a single posterior parietal voxel of 86 people (31 children, 22 adolescents, 33 adults), GABA+ and Glx fall steeply in childhood and then stay stable ([Thomson 2024](https://doi.org/10.1093/cercor/bhae046), read in passages). Source of the first sentence: [Porges 2021](https://doi.org/10.7554/eLife.62575) | 8 integrated datasets | open text, read in passages |
| Glutamate (MRS) | Lower Glu in older people (d = -0.82), lower Glu+Gln (d = -0.51), higher glutamine (d = 0.43); the MRS technique changes the effect size. [Roalf 2020](https://doi.org/10.1016/j.neurobiolaging.2020.07.015) | 589 adults | open text, read in passages |
| GABA+, Glx and E/I ratio (calcarine cortex) | GABA+ and Glx fall with age, and the E/I ratio falls with them; values corrected for tissue composition. [Salsano 2025](https://doi.org/10.1016/j.neuroimage.2025.121635) | 187 adults aged 19 to 79 | open text, read in passages |
| Serotonin (PET) | Fall with age: large effect in 5-HT2A, moderate in the transporter, small in 5-HT1A. [Karrer 2019](https://doi.org/10.1016/j.neurobiolaging.2019.03.021) | 31 studies, 1,087 adults | open text, read in passages |
| Dopamine D2-like, 5-HT1A and transporter, mu-opioid | Sex differences reported, with results not always in agreement. [Kaasinen 2001](https://doi.org/10.1176/appi.ajp.158.2.308), [Jovanovic 2008](https://doi.org/10.1016/j.neuroimage.2007.10.016), [Zubieta 1999](https://doi.org/10.1176/ajp.156.6.842) | not opened | abstract only |

Two caveats that hold for everything above. GABA measured by MRS includes macromolecules, and the tissue composition in the voxel changes with age, so the fall of GABA with age depends on the correction applied. And Roalf 2020 shows that the choice of MRS technique changes the effect size of glutamate.

## Design decisions (proposed)

The executor and the demo share a core; what changes is how much of it stays in view. These are proposals of mine from the literature, not yet validated by you.

1. **Core:** one neural mass model per region (Jansen-Rit), with excitatory gain, inhibitory gain and filter slope modulated by the receptor densities of the [Hansen 2022](https://doi.org/10.1038/s41593-022-01186-3) atlas, following the design of [Coronel-Oliveros 2021](https://doi.org/10.1371/journal.pcbi.1008737).
2. **Uncertainty in every parameter:** each value carries a mean, an interval and an evidence label (read in full, abstract only, hypothesis).
3. **No E/I truth from EEG:** the aperiodic slope enters as a comparable output, not as a validated measure of excitation and inhibition ([Chakravarty 2025](https://doi.org/10.1038/s42003-025-09315-x)).
4. **Competing hypotheses per condition:** in Down syndrome, for example, excess inhibition and greater relative excitation coexist as selectable scenarios.
5. **Teaching layer:** two to four controls (excitation, inhibition, one or two neuromodulators), a simple visual output and the evidence sentence next to each control, on the same core.
6. **Phase 3:** compare your signals with a reference recorded on the same device and protocol; the minimum number of controls I had noted has no confirmed source, so I do not fix it yet. With a single person, the result is descriptive, not a diagnosis.

## Rounds 5 and 6: gaps addressed (2026-12-30)

Each item says how the paper was read: **open text, read in passages** (I opened the full text and read the abstract, sample, main results and limits, not every section) or **abstract only**. Numbers marked abstract-only should be checked in the paper before going into the thesis.

### Bipolar disorder: dopamine and E/I balance

- [Ashok 2017](https://doi.org/10.1038/mp.2017.16) (systematic review; open text, read in passages) gathers the dopaminergic evidence in bipolar disorder and shows it as mixed. In mania, striatal D2/3 appears raised in psychotic mania (a tracer that also binds 5-HT2; needs replication); one study in mania without psychosis (Yatham, cited by the review) found no D2 difference, and the authors conclude hyperdopaminergia in mania, and the increase in D2/3 in postmortem tissue is limited by phase of illness and medication. In the euthymic state, the dopamine transporter (DAT) is raised in drug-naive euthymic patients (Chang) and lowered in a mixed euthymic plus depressed group (Anand); in bipolar depression DAT is inconsistent. Answer to the gap "D2 PET in bipolar disorder": there is no single usable value; the executor should treat dopamine in bipolar disorder as a hypothesis with uncertainty, not as a fixed parameter.
- [Tseng 2024](https://doi.org/10.1017/S0033291724001326) (abstract only): 34 euthymic patients and 55 controls, MRS; higher Glx/GABA ratio in the posterior cingulate (p = 0.002 for Glx), driven by higher Glx (p = 0.002). It goes in the same direction as the finding of elevated Glx that the notebook already had.

### Autism: the direction of glutamate

- [Du 2023](https://doi.org/10.1038/s41380-023-02079-y) (meta-analysis; abstract only): lower GABA and NAA in the frontal cortex, increased glutamate in the prefrontal cortex; age modifies the effect for some metabolites.
- [Thomson 2024](https://doi.org/10.1016/j.neubiorev.2024.105728) (already read): lower GABA and NAA, more marked in children and in limbic regions.
- [Kubota 2025](https://doi.org/10.1038/s41380-025-03440-z) (open text, read in passages): 7 T, 33 adults with autism and 52 controls; higher glutamine in the thalamus (p = 0.008) and in the right temporoparietal junction (p = 0.006), with no effect of diagnosis on the Glu/GABA ratio. The authors speak, in a presumed way, of an increased glutamine-glutamate cycle.
- Reading: the apparent divergence about glutamate disappears in part when region, age and whether the method distinguishes glutamate from glutamine are separated. What holds in more than one study is lower GABA/NAA; the direction of glutamate depends on region and method.

### What MRS can and cannot say about E/I

- [Steel 2020](https://doi.org/10.1016/j.neuroimage.2020.117112) (open text, read in passages): 220 people in 19 centers; GABA+ and Glx correlate (R = 0.52), and the correlation falls when NAA and creatine are controlled for, so part of it reflects regional metabolism.
- [Rideaux 2022](https://doi.org/10.1016/j.neuroimage.2022.119273) (open text, read in passages): 193 adults at 7 T. There was no common GABA+/Glx ratio in the prefrontal cortex; there was a common GABA+/glutamate ratio in the prefrontal and the occipital (what happens with Glx in the occipital I did not check). The authors conclude that GABA+ and glutamate measure E/I more reliably than Glx. Caveat: a static ratio of concentrations is not the functional balance measured by electrophysiology.

### Down syndrome in humans

In my search, what exists in people is MRS, cerebrospinal fluid samples and postmortem tissue; I did not find GABA receptor PET or GABA MRS in Down syndrome. The excess-inhibition hypothesis remains supported only in mice.

- [Lin 2016](https://doi.org/10.1016/j.nicl.2016.06.001) (reading level not recorded): 22 adults with Down syndrome and 15 controls, posterior cingulate. Lower NAA and Glx only in those with dementia; higher myo-inositol (a glial marker) in all participants with Down syndrome.
- [Dekker 2017](https://doi.org/10.1016/j.dadm.2017.11.001) (reading level not recorded): postmortem tissue from only 4 people with Down syndrome without Alzheimer's, 17 with Down syndrome and Alzheimer's, 11 with early Alzheimer's and 10 controls; the norepinephrine metabolite MHPG was lower in Down syndrome versus controls. Minimal sample.
- [Belbin 2020](https://doi.org/10.1186/s13024-020-00398-0) (reading level not recorded): NPTX2 in cerebrospinal fluid, a marker of the inhibitory circuit, lower in Down syndrome versus controls (34 controls).

### Hormonal, menopause and cycle

The search for PET by menstrual phase and by estradiol returned mostly animal studies and narrative reviews. The review [Menopause and Mental Health](https://doi.org/10.1007/s12325-025-03427-w) (open text, read in passages) states that estradiol modulates serotonin and that progesterone becomes allopregnanolone, which acts on the GABA receptor; it is a narrative review, not receptor data in humans. Gap partly open: human PET by hormonal phase is missing.

### Borderline: update

[Sublette 2026](https://doi.org/10.1016/j.jpsychires.2026.05.028) (abstract only; the full text came back empty from the database): 5-HT1A by PET with [11C]WAY-100635 in mood disorders with borderline (n = 21), without borderline (n = 63) and controls (n = 27). The higher binding is associated with the mood disorder, not with borderline.

### Stress and arousal in models

- [Lehue 2025](https://doi.org/10.1371/journal.pcbi.1012852) [Warning: Crossref lists a new version of this article, from Nov 4, 2025; I read a version that may be earlier and I do not know what changed, so check the details below in the current text before using them.] (open text, read in passages): a whole-brain Wilson-Cowan model, with empirical connectome and heterogeneous receptivity map; acetylcholine enters as coupling and norepinephrine as input-output slope (gain). Sleep EEG-fMRI data: the dataset has 71 participants, but the analysis uses N = 15 with all stages (W, N1, N2, N3); version read: Feb 2025 preprint. Design point: norepinephrine as gain and acetylcholine as coupling is an already-used model that the executor can copy for arousal states.
- [Munn 2021](https://doi.org/10.1038/s41467-021-26268-x) (open text, not yet read in depth; only what the abstract and the opening of the text give): the ascending arousal system (locus coeruleus and basal forebrain) modulates cortical neural gain and the low-dimensional energy landscape, in fMRI of meditators. Method details and numbers are left for reading before use.

### Hormonal: pending

Oxytocin, PET tracer: in the searches I did I found few studies, and the brain tracers tested failed in animals. [Vidal 2017](https://doi.org/10.1016/j.nucmedbio.2017.07.008) concluded that [11C]PF-3274167 is not suitable for the rat brain, and [Marzano 2017](https://doi.org/10.1002/jlcr.3535) concluded the same for GSK tracers in pig (both abstract only). The most recent thing that appeared is from breast tumor, not brain. This does not prove that no tracer exists today, only that I did not find one validated in the human brain.

### Thesis axis: new readings

- [Livezey 2020](https://doi.org/10.1093/bib/bbaa355) (review; arXiv v1 of May 2020, read in passages on 31/12): covers feedforward networks, CNN, RNN (LSTM, GRU) and others; inputs from neural firing to fMRI; says deep learning has surpassed linear methods, but gives no numbers. Limits stated: little data, interpretability, signal change between days (for example, a small electrode shift) and computational cost in real time.
- [Guetschel 2024](https://doi.org/10.1088/1741-2552/ad8962) (review; same form of reading): 81 articles on deep representation learning in EEG; most use transfer learning; there is no standard benchmark nor a foundation model adopted by the community. The abstract says 31 articles with autoencoders, but the methods say 34; use the number with caution.
- [Pun 2024](https://doi.org/10.1038/s42003-024-06784-4) (bioRxiv preprint, March 2024; read in passages on 31/12): the performance of iBCI degrades when the relation between intention and neural activity changes; it proposes an instability measure that needs no intention labels, tested on 2 participants (r = 0.93 and 0.72), to decide when to recalibrate; it does not propose a more robust decoder.
- **Neuralink:** the OpenAlex search found commentaries, overviews and ethics ([Lavazza 2025](https://doi.org/10.3389/fhumd.2025.1553905), conceptual analysis read in passages (trial registered only on 21/05/2024); [Drew 2024, Nature, news](https://doi.org/10.1038/d41586-024-00304-4)), and not a primary peer-reviewed report of the trial results. The company's performance numbers remain company information.

## Round 6 (2026-12-30, part 2): childhood, hormonal cycle and fundamentals

### Childhood and adolescence: GABA and glutamate across age

- [Thomson 2024, Cerebral Cortex](https://doi.org/10.1093/cercor/bhae046) (open text, read in passages): single-voxel posterior parietal 1H-MRS, 86 participants with usable data (31 children, 22 adolescents, 33 adults). GABA+ and Glx fall steeply across childhood and become more stable in early adulthood; total creatine and choline rise; NAA and myo-inositol stay relatively stable. GABA+ correlated positively with recognition memory. The text says sex had no significant effect on any metabolite, except total choline. Limits the article itself declares: values corrected with adult reference parameters, which may not hold in children, and a single region. For the executor: it serves as a normative reference curve for one region (parietal), not for the whole brain.
- [McKeon 2024](https://doi.org/10.1016/j.pneurobio.2024.102695) (abstract only): the maturation of the prefrontal cortex in adolescence is proposed as a critical period in which the balance between glutamatergic excitation and GABAergic inhibition is reorganized. Audit of 31 Dec: it is a measured study (7 T MRS + EEG, N = 164, ages 10 to 32), not only a hypothesis; full text not yet read.
- [Saleh 2024](https://doi.org/10.1002/aur.3253) (only title and start of the abstract): GABA and glutamate in the temporal cortex of autistic children; result not read.

### Menstrual cycle and sex

The search for dopamine or serotonin PET by sex in healthy adults came back with zero results in PubMed (a query too restrictive, so this does not show an absence of studies). The menstrual cycle one was misinterpreted by PubMed (the OR joined loose terms) and returned mostly unrelated work, such as co-release of dopamine and GABA in animals; the only useful item was a systematic review of neuroimaging in premenstrual dysphoric disorder ([Dubol 2021](https://doi.org/10.1016/j.yfrne.2020.100838), abstract only). Gap open: redo with a simpler query. For now, sex differences in the simulator remain supported by Smart 2019 (mGlu5) and Karrer 2019 (serotonin), and those by hormonal phase by narrative reviews.

### Fundamentals: summation of synaptic potentials

An open chapter, [Synapses, Neurotransmitter Receptors (ch. 4, Summation of Synaptic Potentials)](https://uw.pressbooks.pub/synapses/chapter/summation-of-synaptic-potentials/), covers what I previously had only as general knowledge. Summary of what the page says: a single synaptic potential is usually under 1 mV, so many inputs need to add up to reach the threshold. Temporal summation occurs when repeated firing from the same input arrives before the previous potential has decayed. Spatial summation occurs when inputs from different synapses arrive at the same time and combine. Inhibitory potentials can fully or partially cancel excitatory ones. Potentials weaken with distance to the firing zone (length constant). Limit of the source: the page gives no book title, authors or license, so it serves as didactic support, not as a formal thesis reference; for the thesis, cite the corresponding chapter of a textbook such as Purves (ch. 7, sections "Excitatory and Inhibitory Postsynaptic Potentials" and "Summation of Synaptic Potentials", whose text I have not yet opened; I only saw the table of contents).

### Shine 2021: correction notice

Crossref lists [an "Author Correction"](https://doi.org/10.1038/s41593-021-00891-9) from June 21, 2021 for the original article (DOI 10.1038/s41593-021-00824-6), but the record does not say what was corrected. The text of the notice has not yet been read (the attempt at Europe PMC hit an access limit). Until then, Shine 2021 numbers stay as "to check".

## Gaps and next rounds

- [ ] Dopamine receptor PET in bipolar disorder (the search returned reviews and one transporter study)
- [ ] Stress and arousal: no neurotransmitter model by state was chosen
- [ ] Autism: Thomson 2024 (no overall Glu/Glx difference) and Du 2023 (region-specific, abstract only) are not a sign disagreement; Du's text is closed access and stays at abstract level
- [ ] Down syndrome in humans by robust PET or MRS (today only EEG and one null Glx study)
- [ ] Menopause, puberty and hormonal cycle by receptor
- [ ] Open the published correction of Shine 2021 and the new version of Coronel-Oliveros 2021 before using numbers from them
- [ ] Find a source for the caveat that static MRS does not index E/I
- [ ] Read Dalla Porta 2026 (today I only know it from an announcement)
- [ ] Open the studies of sex in dopamine, 5-HT1A and opioid PET, today only in abstract

* [ ] Fundamentals: partly resolved in Guides 1 and 2 (OpenStax textbooks cover neuron, synapse, neurotransmitters, hormones, oxytocin and fear); still no open textbook page for mGlu5, for MRS and for the Hz ranges of alpha, theta and delta
* [ ] Thesis: Livezey and Guetschel were read in passages on 31/12 and still need a page-by-page reading; I have not yet found a primary Neuralink publication in a journal or technical document; confirm whether a PET tracer exists for the oxytocin receptor; widen the prosthesis search (Guide 5: only Flesher 2021 read in text, and amputees only by abstract)
* [ ] Thesis: check the numbers of Willett 2023, Card 2024 and Wairagkar 2025 against the text of the articles before citing in the work

## Sources

Seventeen articles had their full text opened. The seven in the first half of the list were read in more depth; for the others I read the abstract and passages (sample, main methods and limits), not every section: Hansen 2022, Chakravarty 2025, Coronel-Oliveros 2021, Thomson 2024 (autism), Martínez-Cañada 2023, Geiger 2024, Karrer 2019, Porges 2021, Roalf 2020, Salsano 2025, Tan 2014, Goeldner 2022, Davis 2025, Deiber 2023, Chmiel 2025, Giannoulis 2025 and Sano 2024. The DOIs cited in the notebook were checked against the registry and none appears as retracted.

These remain abstract only or record only, and are marked so where they appear: Smart 2019 (the earlier record said open text, and Guides 2 and 3 record abstract only; treat as abstract only until checked), Shine 2021 (has a published correction), Gao 2017, Østergaard 2024, Du 2023, Zhang 2026, Simmonite 2023, Sublette 2026 (full text did not come from the database), Zorrilla de San Martín 2018, Le 2026, Kaasinen 2001, Jovanovic 2008, Zubieta 1999, Patkee 2021, Dalla Porta 2026, Teng 2025. Coronel-Oliveros 2021 has a new published version that I have not yet opened.

## Round log

**Deepening guides (Dec 30, 2026).** Five separate documents (plus two later ones, named at the end of this paragraph) explain and deepen the notebook, with analogies marked as mine, tests and answer keys: [Guide 1, from neuron to feeling](01-guide-neuron-to-feeling.md); [Guide 2, neurotransmitters, hormones and receptors](02-guide-neurotransmitters-hormones-receptors.md); [Guide 3, how the brain is measured](03-guide-measuring-the-brain.md); [Guide 4, autism, Down syndrome, bipolar disorder and borderline](04-guide-conditions-and-evidence-level.md); [Guide 5, AI and brain-computer interfaces](05-guide-ai-and-brain-computer-interfaces.md); later came [Guide 7, the model and its limits](07-guide-the-model-and-its-limits.md) (Guide 6, the review and map of the guides, is Portuguese only). New sources that entered only in Guide 5, not yet in this notebook: Flesher 2021 (arm prosthesis by BCI, read in passages), Bouton 2016 (metadata only), Hargrove 2017, Savitz 2025 and Okorokova 2018 (amputee prostheses, abstract only). State on Dec 30, 2026: the tables of Conditions and Sex and the list of Gaps were updated with Rounds 5 and 6; the list of Sources does not yet have a line for each article that entered only in Guides 4 and 5.

| Date | Round | What went in |
| --- | --- | --- |
| 2026-12-30 | 3 | Full reading of Down syndrome, borderline (PET and EEG), bipolar disorder (PDE10A), sex in mGlu5, GABA and glutamate across life; notebook created |
| 2026-12-30 | 2 | Full reading of Hansen, Chakravarty, Coronel-Oliveros, Thomson, Martínez-Cañada, Geiger and Karrer; conflict between human and mouse Down syndrome; correction of three wrong references |
| 2026-12-30 | 1 | First literature review, with abstracts only |

**Round 4 (2026-12-30):** fundamentals chapter (from tissue to sensation) with open textbooks, section on AI, brain interfaces and prostheses for the thesis, and correction of two citations in the fundamentals chapter that had no opened page behind them.

## Round 7 (2026-12-30): verification gaps

- **Shine 2021, correction.** The Nature page for the [Author Correction](https://doi.org/10.1038/s41593-021-00891-9) says the image credit for Fig. 3f and one reference (van den Brink, Pfeffer and Donner, 2019) were missing and were fixed in the PDF and HTML. I read this through an automatic summary of the page, not the text. Nothing indicates changed numbers; Shine's numbers stay "not read in full".
- **Coronel-Oliveros 2021, "new version".** Crossref records a "new version" of the [article](https://doi.org/10.1371/journal.pcbi.1008737) dated 2021-03-02, two weeks after publication; the record does not say what changed. I read the PubMed Central text of the version (passages only: introduction, parts of the model and discussion). Confirmed: 90-region connectome (AAL atlas); the parameters α, β and r0 are static (tonic neuromodulation); the authors themselves propose receptor maps for heterogeneous expression as future work, which is what the executor will do with the Hansen 2022 atlas. The numerical parameter values were not read; check them in the paper before coding.
- **Not resolved this round:** PET by sex and cycle phase (two PubMed searches returned only unrelated work), full text of Du 2023 and the oxytocin PET tracer (not retried), a primary Neuralink source. Still open.

## Round 8 (2026-12-30): requests from Claude Code for executor v0

Source: `docs/handoff/001-analise.md`, `003-research-resting-synchrony.md` and `status.md`. No DOI of this round was checked against Crossref; they come from OpenAlex records. Reading level of each item in parentheses.

### Nicotine and acetylcholine: what supports each direction
- [Coronel-Oliveros 2022/23, NeuroImage 265:119782](https://doi.org/10.1016/j.neuroimage.2022.119782) (online Dec 2022, volume dated Jan 2023). I read the text of preprint version 4 through an automatic summary of the page, not the published text; the two may differ.
- Data: 18 healthy right-handed smokers, double-blind crossover, 4 mg nicotine gum versus placebo, at rest and in a Go/No-Go task.
- Model: nicotine **lowers** the global coupling α and, with it, the feedback-inhibition constant C4 = (0.3 + 0.6α)C. Fitted values: α = 1.315 (placebo, rest), 1.290 (nicotine, rest), 1.240 (nicotine, task). Sweeps: α from 0.8 to 1.5 and β from 0 to 0.06.
- **Mind the scale:** these ranges are not those of the 2021 paper (α 0 to 1, β 0 to 0.5). The two scenarios must not share values.
- Direction: the 2021 model has more acetylcholine → more local inhibition → integration. The 2022/23 model has nicotine → less coupling and less inhibition → segregation. The authors say it differs from an earlier model (higher gain, lower coupling) by using reduced feedback inhibition. They also state that nicotine is not a full pro-cholinergic drug like cholinesterase inhibitors. So the two directions are not a direct contradiction but two scenarios with different drugs and parameterizations.
- **α4β2 map:** PET map in 100 Schaefer regions. Modest negative correlation with the change in nodal strength, task only (p = 0.0471; r was not in what I read). Adding the map to the model **did not improve fit** (p = 0.4291 against uniform surrogates and 0.2367 against random ones). Consequence: the nicotine lead with k = -0.1 has no support from the paper itself; k stays a hypothesis.
- Limits stated by the authors: the model is too complex to prove causation; connectome and PET maps are not individual and come from different populations; small sample; smokers may have more nicotinic receptors than the non-smokers behind the maps.

### From receptor density to parameter: what the literature does
I found no published first-principles conversion from receptor density to a parameter; practice is linear scaling with free parameters fitted to data. All abstract only unless noted.
- [Deco 2018](https://doi.org/10.1016/j.cub.2018.07.083): a 5-HT2A map modulates gain in a mean-field model fitted to LSD data (description taken from the library below; the OpenAlex abstract was empty).
- [Gendra 2024](http://hdl.handle.net/10230/69601) (thesis): 5-HT2A density controls the average synaptic gain of excitatory connections onto layer 5 pyramidal cells, in a laminar model.
- [Monge-Asensio 2026](https://doi.org/10.3389/fncom.2026.1854866): adrenergic and dopaminergic receptors, atomoxetine; per-receptor parameters alone did not differ between conditions, but their collective organization converged toward binding affinities.
- [Zhou and Funck 2026](https://doi.org/10.5281/zenodo.22968444) (software library, Apache-2.0): symbolic expressions such as a + b × receptor, with free a and b fitted to fMRI. Same form as our rule base × (1 + k × z).
- [Bossard 2026](https://doi.org/10.48550/arxiv.2608.00306) (preprint): receptor-aware models suit selected mechanistic questions, but a macroscopic fit does not identify a unique molecular cause.
- [Siebenhühner 2024](https://doi.org/10.1016/j.isci.2024.111111): receptor densities covary with the centrality of resting MEG phase-synchrony networks: positively in delta, theta and gamma (and in low alpha for GABA-A and NMDA) and negatively in high alpha and beta, with GABA, NMDA, dopamine, muscarinic and most serotonin receptors; 5-HT1b, mu-opioid, H3, CB1 and a4b2 show negative covariance from delta to beta (preprint, full text). Useful to check direction, not to set parameters.
- Conclusion: k should be an explored interval, labeled hypothesis. Nothing found that converts sex or age differences into a parameter.

### 2026 biophysical twins paper (age and sex)
[Herzog 2026, Nature Biomedical Engineering](https://doi.org/10.1038/s41551-026-01823-3) (abstract only; paywalled): resting fMRI of 6,986 people in 16 countries (controls, mild cognitive impairment, Alzheimer's, frontotemporal dementia). Individual twins fit better than group models, reproduced the link between regional excitability and brain volume, and "captured age, sex and neurodegeneration". That is **fitted** excitability, not converted receptor density. The abstract says code and over 3 million simulations were released; I did not check where.

### Schaefer map: origin and terms
- The parcellation is from [Schaefer 2018](https://doi.org/10.1093/cercor/bhx179), distributed in the Yeo group's CBIG GitHub repository. I could not confirm that repository's license (the page did not open). **Paper read in real text (Edge, 2026-12-31, full OUP page text):** the gwMRF method was applied to 1489 young adults aged 18-35 from GSP, and the paper publishes **400, 600, 800 and 1000**-parcel parcellations; the **100-parcel** version we use is **not in the text I read** (the paper points to the repository; the number 100 comes from the repository/Hansen, not verified here). The authors cluster the parcels into 7 and 17 networks as in Yeo 2011.
- Hansen repository (`netneurolab/hansen_receptors`): CC BY-NC-SA 4.0 per its README (read through an automatic summary, copy dated 2026-11-22). Its `data/schaefer` folder holds group-averaged structural and functional networks for the Schaefer atlas; the source dataset and parcel count are **not** in what I read. PET maps: cite the original papers (Table S3 of the repository). MEG data: HCP open-access terms.
- Pending: confirm the connectome's origin (probably HCP, unverified) in Hansen 2022 or the repository files before publishing derivatives.

### Resting working point (answer to question (a))
See `docs/handoff/003-answer.md`. Short version: no published resting Kuramoto order value usable as a target was found; criteria were found instead (metastable regime, intermediate and variable synchrony, alpha-band peak, conduction delays).

### Round 8, addendum: multi-frequency model with inhibitory plasticity (2026)
[Coronel-Oliveros 2026, PLoS Comput Biol 22:e1013463](https://doi.org/10.1371/journal.pcbi.1013463) (open text, read in passages: introduction, parameter table, ρ, K and sleep results, limitations; text from PubMed Central).
- **Problem it addresses:** saturation of the sigmoid by hyperexcitability in whole-brain neural mass models. The fix is inhibitory synaptic plasticity (ISP): one extra equation adjusts the feedback inhibition C4 to keep the pyramidal firing rate near a target ρ, with time constant τ. This may relate to our saturated point (integration 0.99), but sigmoid saturation and synchrony are different things; it is a hypothesis to test, not a fact.
- **ρ is not a frequency.** It is a firing-rate target and shifts the excitation/inhibition operating point: low ρ gives delta-theta oscillations, intermediate gives alpha, high gives beta-gamma (figure 4D, at K = 0.5).
- **Two subpopulations per region** (alpha and gamma), with proportion rα. Table: A^α 3.9; B^α 26.4; a^α 120; b^α 60; ξmax 5; r 0.56; threshold 6 mV; C 135. **These differ from the 2021 paper** (A 3.25; B 22; a 100; b 50): another parameterization.
- **Data fitting:** source-reconstructed EEG of healthy participants (45, from an automatic summary of the text), AAL 90-region connectome. 41-value grids: K 0 to 1, ρ 1 to 4 Hz, τ 0.01 to 50 s (log scale). Sleep fit: wake K = 1.44 and ρ = 2.56 Hz; N3 K = 0.52 and ρ = 2.1 Hz (mean of 50 seeds). The sleep fMRI sample sizes do not agree inside the paper (71 in the results text; 63 included and 15 analysed in the methods).
- **Authors' limitations, which match our plan:** excitability is modulated homogeneously; they propose region-specific modulation from receptor and gene-expression maps. Drug effects remain experimentally unvalidated, and simulated signals are less regular than a classical alpha.
- **Code:** per the paper, GitHub `carlosmig/EEG-Dementias` (folder "JR ReDLat + Sleep"), mirrored on Zenodo (10.5281/zenodo.18841259). I could not open the repository (the reading service hit its limit) or Zenodo (blocked here); the code license is not in the text I read. Check the license before any use.
- First paper of the ISP mechanism, from the reference list only, not read: [Homeodynamic feedback inhibition control in whole-brain simulations](https://doi.org/10.1371/journal.pcbi.1012595).

### Round 9 (2026-12-30): two experiments on the v0 model
These are not literature findings: they are simulations of our model, not yet merged into main (branches `exp/isp` and `exp/delays`).
- **Conduction delays:** nothing changes below about 7 ms (uniform); from 8 ms the peak moves to ~8 Hz, but integration falls to the chance floor. The switch is abrupt.
- **Inhibitory synaptic plasticity (ISP):** removes the collapse at high alpha, but the peak stays at ~5 Hz and the saturated point (alpha 0.5) stays at 0.99. It needs hundreds of seconds to settle.
- So far an alpha-band peak has appeared only together with low synchrony. Combining the two is a hypothesis to test, not a result.
- Delay sources were read in passages only (Williams 2023; Siebenhuhner 2025). Details: `docs/handoff/004-result.md`, `005-result.md`, `006-answer-to-code.md`.

**Correction (2026-12-30, Claude Code review):** where Round 9 says "chance floor", integration of about 0.03 is in fact **below** chance (phases tend to cancel). The floor for N independent phases is about 0.886/sqrt(N): 0.089 for 100 regions, 0.073 for 148. The Kuramoto parameter only sees equal phases, so it cannot tell cancelling phases from unrelated ones.
**New empirical value:** [Williams 2023](https://doi.org/10.1016/j.neuroimage.2023.120318) (open text, read in passages) reports, in source MEG, alpha 8 to 12 Hz, 75 people, eyes open, 148 regions, a Kuramoto order parameter with mean 0.05 and SD 0.03, and a median pairwise wPLI of 0.09. Not a target or a validation: region count, filter and source reconstruction differ from ours. Details in `docs/handoff/007-answer.md`.

**Addendum (Round 9): what Williams 2023 says about delays.** [Williams 2023](https://doi.org/10.1016/j.neuroimage.2023.120318), open text read through Sec. 3.7 and the Discussion (supplementary figures and the numbers in Fig. 6 not seen). The paper compares three delay models (isochronous, mixed, distance-dependent) with a Wilson-Cowan oscillator, peak 12.9 Hz at prior means (data: 9.83 Hz). Median wPLI of the fitted models: 0.35, 0.27 and 0.17, against 0.09 measured; Kuramoto 0.05 to 0.06 against 0.05. The distance model beat the version with shuffled delays (Sec. 3.7). Not found: correlation between simulated and measured networks, or locking falling with distance. Velocity prior 8 +/- 2 m/s and delay prior 10 +/- 3 ms (priors, not results). Details in `docs/handoff/008-answer.md`.

## Round 10 (2026-12-30): ISP checks and scenario inventory

Source: `docs/handoff/015-answer.md` and `016-answer.md`. Read depth in parentheses.

**Summary:** (1) our `zeta_pyr` "full" mode matches the 2026 ISP paper, which has **no delays**; (2) C4 is absolute and the paper gives **no C4min**; (3) rho 3.25 to 3.75 lies outside the paper's range (2.0 to 3.0); (4) no paper links MRS GABA/glutamate to Jansen-Rit B/A; (5) 5-HT2A in Deco 2018 modulates only the excitatory gain; (6) only aging and Down syndrome have a clear direction in alpha peak frequency.

### ISP model (full text read)
- [Coronel-Oliveros 2026](https://doi.org/10.1371/journal.pcbi.1013463) (full text; figures, supplement and reference list not seen; equations come from a text conversion): zeta_pyr = S(x1 - x2) and the long-range term enters the x1 equation, so "full" matches the paper. C4 rule: tau dC4/dt = zeta_inh (zeta_pyr - rho)(C4/C - C4min/C)^beta, beta = 1; initial C4 = 0.25 C; **no C4min value** in the text or Table 2 (3.375 is a hypothesis). Table 2: rho = 2.5 (range 2.0 to 3.0). Fits: wake rho = 2.56, K = 1.44; N3 rho = 2.1, K = 0.52 (young-adult connectome, 90 x 90 AAL, 31 men, not the 82-region ReDLat one; no delays; r_alpha = 0.5; with K = 0.5 and r_alpha = 0.5, low rho gives delta-theta, intermediate alpha, high beta-gamma). Simulated N3 EEG shows high-amplitude slow oscillations.
- [Stasinski 2024](https://doi.org/10.1371/journal.pcbi.1012595) (passages): a different rule (wFIC multiplies y2 inside the sigmoid), with delays (tract length / 5 m/s), fitted to fMRI. A TVB precedent for JR + inhibitory plasticity + delays.
- **Our hypothesis:** under ISP, C4 is a state variable; "reduce C4 by x %" is not a valid perturbation. Acetylcholine and nicotine stay at k = 0.

### Linking neurochemistry to parameters (016)
- No Jansen-Rit neural-mass paper found that converts GABA or glutamate (MRS) into B or A. DCM drug studies give direction without a transferable size: [Moran 2011](https://doi.org/10.1371/journal.pone.0022790) (isoflurane in rats; glutamatergic EPSP falls linearly, GABAergic IPSP rises and saturates; abstract), [Adams 2020](https://doi.org/10.1523/jneurosci.1689-19.2019) (tiagabine; abstract), [Shaw 2020](https://doi.org/10.1016/j.neuroimage.2020.117189) (ketamine; abstract and snippets). The executor's 20 % stays a hypothesis with no source for its size.
- [Deco 2018](https://doi.org/10.1016/j.cub.2018.07.083) (full text, accepted-manuscript PDF): the 5-HT2A map multiplies **only** the excitatory gain, g0 = 1 + sE x density, with sE about 0.2 (fit to LSD; Eq. 12 of the paper, positive sE at the optimum; sE = 0 is placebo; 90 AAL regions). Mean-field model, not Jansen-Rit. A shuffled map fits worse (p < 0.0016).

### Regions (016)
- [Thomson 2024](https://doi.org/10.1016/j.neubiorev.2024.105728) (full text): GABA lower in the limbic group, in children; anterior cingulate g = -0.4 (p < 0.05, not at the strict threshold); glutamate and Glx no significant effect in any region.
- [Du 2023](https://doi.org/10.1038/s41380-023-02079-y) (**abstract only**; full text not reachable): NAA and GABA lower in frontal cortex, glutamate higher in prefrontal cortex.
- [Davis 2025](https://doi.org/10.1016/j.bpsc.2024.11.014) (full text): AAL atlas ROIs (dorsolateral and ventromedial PFC, orbitofrontal, amygdala, insula, anterior cingulate); the mGlu5 result is **one averaged value** (18.43 % above controls, d = 0.84; 15.21 % above depression); 18 per group, 13 women and 5 men in each.

### Expected EEG direction (016)
- Aging: slower peak alpha ([Merkin 2021, preprint](https://www.biorxiv.org/content/10.1101/2021.08.31.458328v1.full-text): 85 younger, 92 older; after aperiodic correction the peak stays slower and peak power no longer differs).
- Autism: [Neo 2023](https://doi.org/10.1038/s41398-023-02681-2) (abstract and methods read): lower relative alpha (g = -0.35), higher gamma (absolute 0.37, relative 1.06), delta, theta and beta similar; age, sex and IQ did not moderate; **peak frequency not analysed**.
- Bipolar: [Su 2024](https://doi.org/10.3389/fnins.2024.1424666) (abstract and snippets): power mostly increased in delta, theta, beta and gamma; alpha heterogeneous.
- Down syndrome: [Hamburg 2021](https://doi.org/10.1186/s11689-021-09392-z) (abstract): slower spectrum, less alpha and beta, greater peak-frequency variance (adults, 25 vs 25).
- Borderline: see Deiber 2023 and Chmiel 2025 above; lower relative alpha, higher delta.
- Consequence for the executor: autism, bipolar and borderline can fail a check only if the executor measures **relative band power**.

### Still needing reading or a person
- Du 2023 is closed access with no open copy (checked in OpenAlex): it stays at **abstract level**; use Thomson 2024 (open, read in full) for region and age. Davis 2025 per-region values (not in the paper); full text of Moran, Adams, Shaw, Su, Hamburg.

## Round 11 (2026-12-30): EEG direction by age, sleep and nicotine

Source: `docs/handoff/019-answer.md`. Read depth on each item; almost all abstract or snippets.

**Summary:** (1) the 2026 ISP paper says only, in a sentence about a figure, that simulated N3 shows high-amplitude slow oscillations, and it reports **lower** connectivity in N3, not phase synchrony; (2) childhood: slower alpha peak and more relative delta and theta; (3) bipolar: most studies measure **absolute** power, so relative shares have no direction; (4) no numbers for band shares in healthy adults found; (5) nicotine: less delta and theta, more beta and a **faster** alpha peak.

- **N3 sleep (ISP 2026, full text):** no amplitude number in the text; it speaks of "high amplitude slow oscillations" (Fig. 9D, figure not seen). fMRI and EEG-envelope connectivity fall in N3 (K = 0.52 against 1.44 in wake). No phase-synchrony measure. Our model with low rho **locks** the network (R 0.93 to 0.98), the opposite of what the paper fits. Hypothesis; mark as a limit.
- **N3 in people:** 0.5 to 2 Hz waves, peak-to-peak above 75 µV, frontal, in at least 20% of a 30 s epoch ([Ishii 2024](https://doi.org/10.3389/frsle.2024.1322995), abstract and snippets). The microvolt limit does not apply to the model.
- **Childhood and adolescence:** alpha peak rises with age and relative density moves to higher frequencies, with a general fall in power, mostly delta and theta ([Miskovic 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4554821), abstract); after separating the aperiodic signal, peak frequency rises, not power ([Cellier 2021](https://doi.org/10.1016/j.dcn.2021.100969), 96 people aged 3 to 24, abstract); in MEG at 9 to 17 years, in males delta and theta fall and beta and gamma rise ([Cerebral Cortex 2022](https://doi.org/10.1093/cercor/bhac023), abstract).
- **Bipolar ([Su 2024](https://doi.org/10.3389/fnins.2024.1424666), Table 4 read):** 10 studies, mean quality 5.6 of 9; power mostly **absolute**; alpha down in 4, up in 4, not significant in 2. No clear direction for relative shares.
- **Healthy adults at rest:** only source-level normative maps without numbers ([Scientific Reports 2023](https://doi.org/10.1038/s41598-023-39700-7), 17 people, eyes closed, bands 1-4, 4-8, 8-13, 13-30, 30-47.5 Hz). No source with a table to say how far 95% alpha is from real people.
- **Acute nicotine:** less delta and theta, more beta and a higher dominant alpha frequency ([PMC2788071](https://pmc.ncbi.nlm.nih.gov/articles/PMC2788071), abstract); deprivation studies disagree on which bands change ([Foulds 2015](https://pubmed.ncbi.nlm.nih.gov/25491928/)). The model scenario lowers the alpha peak, the opposite. Acetylcholine: not searched.

**Round 11, addendum (acetylcholine):** scopolamine (muscarinic block) raises delta and theta and lowers alpha and beta ([Sci Rep 2017](https://doi.org/10.1038/s41598-017-06165-4), abstract/introduction). Donepezil in healthy older adults lowered alpha and beta and, in a second experiment, raised delta ([PMC3169575](https://pmc.ncbi.nlm.nih.gov/articles/PMC3169575), abstract). Direction: less acetylcholine = slower spectrum; more acetylcholine = no clear direction. Band shares in healthy adults: still no table source; the open LEMON dataset ([Babayan 2019](https://doi.org/10.1038/sdata.2018.308)) allows computing them.

## Round 12 (2026-12-31): audit against real source text

**Why:** Vinicios does not trust automatic page summaries. Eight agents re-read the notebook's sources from real text (PMC full text, repository files, open pages; one also through Edge), each on a range of lines, and compared what the notebook says with what the text says. Reports in `docs/handoff/drafts/audit-A` to `audit-H`. No new numbers were invented; where only an abstract was available it is marked. Not medical or legal advice.

**What holds:** every checked number from Willett, Card, Wairagkar, Hansen (1,238 people, 19 maps), Salsano, Roalf (d = −0.82), Tan, Chakravarty and the open textbook sources; the Coronel-Oliveros 2021 parameters match the executor (A 3.25; B 22; a 100; b 50; C 135 etc.); the Hansen licence is CC BY-NC-SA 4.0 with no extra clauses (0.9931 similarity to the SPDX text; a comparison with the CC site is still impossible, 403); no retraction among 34 records; the Shine 2021 correction (DOI 10.1038/s41593-021-00891-9) concerns only an image credit and a missing reference.

**Corrections (what the notebook said → what the text says):**
1. **Smart 2019 (mGlu5):** "17% higher in men" is the simple mean of 9 regions (prefrontal, striatum, insula, hippocampus, amygdala), without occipital, temporal or parietal; the amygdala alone was not significant (p = 0.062); injected tracer mass was higher in women (p = 0.045); 25 men and 49 women. It is binding potential, not receptor density; the formula and the "more receptors / affinity / occupancy" reasoning are ours. Full text exists in PMC (earlier marked "abstract only").
2. **Glutamate in autism:** there is no "diverging direction". Thomson 2024 (meta-analysis, full text): lower GABA and NAA, no overall Glu/Glx difference. Du 2023 (closed access, abstract only): higher Glu in prefrontal cortex and lower Glx in white matter. Saleh 2024: right temporal GABA +9.8% and Glu −7.9% (56 autistic, 30 controls, ages 7 to 18); no difference on the left.
3. **Two different "Thomson 2024"** (developmental MRS, Cerebral Cortex; autism MRS meta-analysis): label 2024a and 2024b. In the Cerebral Cortex one, the link with memory is small (r = 0.27, GABA+ only) and "one region" is not a limit the authors state. Porges 2021 (frontal GABA rises in childhood) and Thomson 2024 (parietal GABA falls from 5 to 35) differ in region, metric and age: not one curve.
4. **Down syndrome:** Hamburg 2021 finds no different alpha peak (occipital 10.32 vs 10.27 Hz, p = 0.224); peak variance and power differ (more delta and theta, less alpha and beta). Item (6) of the Round 10 summary ("only ageing and Down have a clear alpha-peak direction") overstates Down. An EEG direction for Down comes from Geiger 2024 and Goeldner 2022 (absent or reduced alpha peak, prominent theta near 4 Hz, slower spectrum; Goeldner was in adolescents).
5. **Bipolar, dopamine (Ashok):** Chang (higher DAT) studied euthymic, not depressed, patients; Anand (lower DAT) used a mixed group; elevated D2/3 is mainly in psychotic mania. **Tseng:** the Glx/GABA ratio p is 0.023 (0.002 is Glx alone). The 2026 MRS meta-analysis finds raised Glx and Gln, no difference in Glu or GABA.
6. **McKeon 2024:** a measured study (7 T MRS + EEG, N = 164, ages 10 to 32), not "only a hypothesis" (abstract only read). **Dubol:** 2020, not 2021.
7. **Coronel-Oliveros 2021:** α and β (excitatory and inhibitory gains) are additions by the paper to Jansen-Rit, tied to acetylcholine; "the most used" is not in the text; the paper has no conduction delays or velocity (the 8 m/s and delays are ours); its matrix is AAL-90, ours is Schaefer-100 cortical only. "Parameter values not read" is outdated: read, they match `typical.json`. There is a "new version" flag (2 Mar 2021) on the same DOI; the text read is PMC's.
8. **Coronel-Oliveros 2022/23 (nicotine):** "the α4β2 map does not improve the fit" holds for preprint v4 (23 Oct 2022; p = 0.4291 and 0.2367). v3 (22 Apr 2022) said the opposite in the task (p = 0.0472 and 0.0238). Cite the version; the NeuroImage text was not read (ScienceDirect blocked).
9. **Coronel-Oliveros 2026 (sleep):** K is a fitted global coupling parameter, not measured connectivity (empirical and simulated functional connectivity falls in N3 as a separate statement). Grid 41 × 41 with K 0 to 3 and ρ 2 to 3 Hz; the 1D sweeps use ρ 1 to 4 Hz and τ 0.01 to 50 s. The 45 healthy ReDLat controls (71.2 +/- 7.2 years; 29 women) supplied both the structural connectivity and the resting EEG used in the fit. C4,min has no value in the paper (3.375 is our hypothesis). AAL90 parcellation with 82 areas (includes hippocampus and amygdala). Code and data: the paper declares GitHub (carlosmig/EEG-Dementias) and Zenodo (10.5281/zenodo.18841259); links not tested.
10. **Homeodynamic paper (PMC11637364):** describes the related dFIC mechanism in Jansen-Rit; it is not "the first ISP paper"; the 2026 paper does not cite it in the text read.
11. **Siebenhühner 2024:** the positive covariance with phase-synchrony node strength is in delta to alpha and gamma (GABA_A and NMDA); in high alpha and beta it is zero or negative.
12. **Nicotine (Round 11):** the study's result is only a higher dominant alpha frequency; less delta and theta and more beta come from its introduction. **Neo 2023:** relative gamma comes from only 2 studies. **Davis 2025:** the borderline group had comorbid major depression. **Ishii 2024** is a review; the cited criterion comes from the AASM manual. **Chmiel:** the term is "hyperarousal". **Goeldner:** EEG in adolescents only. **Kubota 2025:** DOI was missing. **Zorrilla 2018** is a review and its DOI does not resolve (check by title in PubMed). **Livezey** is 2021 in print. **Hansen 2022:** the atlas includes subcortical data; only the authors' analyses are cortical. **Oganesian:** the "whole network" limit is not the paper's wording. **LeDoux:** link PMC3600914 is "Evolution of human emotion: a view through fear" (Prog Brain Res), not the Neuron paper.
13. **OpenStax:** the table comes from the chapter on the Papez circuit and includes hippocampus and striatum; the 10 to 15% microglia figure comes only from the Oregon page (MSU and Oregon are the same chapter).
14. **Executor parameters that are our choices, not the paper's (hypothesis):** `nicotine-2023` (α 0.4), `acetylcholine-2021` (α 0.6; β 0.3; within the paper's ranges), `isp_params` (ρ 3.5; τ 0.5, differing from the paper's defaults, 2.5 and 2 s).
15. **Licence/data:** the `cortex.py` comment (line 24) calls OpenNeuroDerivatives CC0, but in ds000114-fmriprep the License field is empty; only the source ds000114 is CC0. Missing from the site credits: HCP acknowledgement and citations, Gorgolewski 2013, Esteban 2019, Fischl 1999 and TemplateFlow, and the CC BY-NC-SA link beside Hansen. The repository still has no LICENSE file. The Kuramoto chance level (0.886/√N) and Williams 2023's 0.05 ± 0.03 were not checked in the text.
16. **Sources list:** 49 of the 82 DOIs in the body are not in it; Simmonite 2023, Patkee 2021 and Teng 2025 have no link; Dalla Porta 2026 has no title or DOI; the Round 3 line says "full reading" of Smart while the list said "abstract only" (now full text).

**Still abstract-only or unread (keep the marks):** Du 2023, Zhang, Kaasinen, Jovanovic, Zubieta, Gao 2017, Le 2026 (read in real text in Edge: abstract, methods, discussion and E/I part; per-study result tables not read), Sublette, Herzog 2026 (closed), Jansen-Rit 1995 (closed), Deco 2018, Gendra 2024, Williams 2023 (read in real text in Edge, see audit-I), Schaefer 2018 (read in real text, see above) and the two Purves pages (NBK10795: by agreement with the publisher the book can only be searched, not browsed; not circumvented).

**Read in passages on 31/12 (round 032; abstract, methods and the sections where each claim was checked, not page by page):** Livezey 2020 (arXiv v1), Guetschel 2024 (31 in the abstract, 34 in the body), Pun 2024 (bioRxiv preprint), Lavazza 2025, Okorokova 2018 (model evaluated against the TouchSim simulator, not in people), Flesher 2021 (bioRxiv preprint, 2019), Thomson 2024 (medRxiv preprint), Davis 2025, Le 2026, Oganesian 2024 and Merk 2022 (PMC accepted manuscripts).

**Request 023 (sources and spreading):** see `docs/handoff/023-answer.md`.
