# Guide 1: from neuron to feeling, step by step

Dec 30, 2026

## How to read this guide

This guide explains, in eight steps, how brain tissue becomes an electrical signal, how that signal passes from one neuron to another, and where science stops explaining what a person feels. It redoes, more slowly, the chapter "How the brain is built" of the simulator's research notebook, and each step ends with a question you can try to answer without looking at the text.

Three kinds of sentence appear here, and I separate them in the text itself:

- **Textbook fact**, always with the link to the page it came from. I read those pages, but only what they say counts as fact.
- **Analogy**, marked as such. It is there to help you picture something, it is not a claim from any source, and every analogy fails somewhere; I say where.
- **What the page does not say**, when a textbook was silent about something you might expect.

The textbooks used are OpenStax Anatomy and Physiology 2e (chapter 12, neural tissue) and OpenStax Psychology 2e (chapter 3). They are open textbooks, and you can cite them in your thesis (TCC) as a source for basic definitions.

## 1. The neuron and the cells around it

Brain tissue has two large groups of cells: neurons, which carry the signal, and glial cells, which support it. The NIH speaks of about 100 billion neurons in the human brain, with many more glial cells ([NIH Catalyst](https://irp.nih.gov/catalyst/22/3/the-other-brain)).

A neuron has three parts that matter for the rest of the guide, according to [OpenStax A&P 12.1](https://openstax.org/books/anatomy-and-physiology-2e/pages/12-1-basic-structure-and-function-of-the-nervous-system):

- **Soma**: the cell body.
- **Dendrites**: branches that leave the soma and receive most of the input coming from other neurons.
- **Axon**: the fiber that connects the neuron to its target; every neuron has one.

**Analogy (not from the source):** think of a house that receives letters. The dendrites are the mailbox with several openings, the soma is whoever reads everything, and the axon is the road along which the reply leaves. The analogy fails in two places: the neuron does not "read", it adds up electrical signals (step 5), and the road does not carry text, only a pulse that is always the same (step 2).

The same page calls the regions with many cell bodies and dendrites **gray matter** and the regions with many axons **white matter**; the white color comes from **myelin**, a fat-rich substance that insulates the axons. It also says that gray matter is not always gray, and can be pinkish or beige.

Glia do not fire pulses the way neurons do, but they support the neuron's activity. A&P 12.1 only says that glia are a supporting "scaffold" and does not separate types. The three types of the central nervous system and their functions are in the [research notebook](00-research-notebook.md), with sources from MSU, Oregon and the University of Queensland: astrocytes help maintain the blood-brain barrier, oligodendrocytes make myelin, and microglia are the brain's immune cell.

**What the textbook does not say:** the page does not mention the axon terminal or the axon hillock; they appear in A&P 12.5, used in steps 3 and 5.

**Test yourself:** if the myelin of a region disappears, what changes in its color and function? (Hint: see step 2.)

## 2. The electrical signal: the action potential

A resting neuron is electrically negative on the inside relative to the outside. [OpenStax A&P 12.4](https://openstax.org/books/anatomy-and-physiology-2e/pages/12-4-the-action-potential) gives "-70 mV" (millivolts) as the resting value, and says that it varies between cells and that -70 is the most commonly used number.

The **action potential** is the pulse the neuron sends along the axon. According to the same page, it happens in stages:

1. **Threshold.** If the input takes the membrane to about -55 mV, voltage-gated sodium channels open. An input that does not reach -55 mV "does not result in an action potential".
2. **Depolarization.** Sodium (Na+) enters the cell, and the voltage rises to about +30 mV.
3. **Repolarization.** Potassium (K+) leaves the cell, and the voltage goes back toward -70 mV.
4. **Hyperpolarization.** The voltage goes a little past -70 mV, because the potassium channels close with a small delay, and then returns to rest.

The page says the action potential is "all or nothing": every pulse reaches the same peak (+30 mV), and a stronger stimulus produces more pulses, and earlier, but not bigger pulses. **Analogy (not from the source):** a doorbell rings the same whether you press it lightly or hard; pressing hard does not make it ring louder, but you can press it more times. The analogy fails because a doorbell has no threshold and no resting state to recover between one ring and the next.

On speed, the page says that myelinated axons conduct by "saltatory conduction", in which the pulse jumps between the nodes of Ranvier (small stretches without myelin), and are faster than unmyelinated ones; wider axons also conduct faster than narrow ones.

**What the textbook does not say:** it gives no speeds in meters per second and does not explain physically why myelin insulates.

**Test yourself:** why does a pulse never arrive "weaker" at the end of a long axon, if the neuron only fires all or nothing? And what happens to a -60 mV signal that does not reach the threshold?

## 3. The synapse: how one neuron talks to another

The electrical pulse reaches the end of the axon, but it does not pass straight to the next neuron: between the two there is a gap, the **synaptic cleft**, and the signal crosses that gap as a chemical message. [OpenStax A&P 12.5](https://openstax.org/books/anatomy-and-physiology-2e/pages/12-5-communication-between-neurons) describes the sequence:

1. The action potential reaches the axon terminal and opens voltage-gated calcium (Ca2+) channels.
2. Calcium makes the vesicles (little bags holding the neurotransmitter) fuse with the terminal's membrane.
3. The neurotransmitter is released into the cleft by exocytosis, crosses the gap by diffusion and reaches the membrane of the next neuron.
4. It binds to a specific receptor, "like a key and a lock".

**Neurotransmitter** is the molecule that carries the message; **receptor** is the protein in the membrane on the other side that receives it. The same neurotransmitter can have several types of receptor, and it is the receptor that defines the effect (step 4).

**Analogy (not from the source):** it is like a post office with a bicycle courier: the electrical pulse travels by wire to the branch, and the letter (the molecule) has to be carried by bicycle along the street to the recipient's mailbox. The analogy fails because the letter is consumed or collected soon afterwards, and the post office has neither the threshold nor the "all or nothing" of step 2.

The message does not stay in the cleft. According to the same page, the neurotransmitter leaves by different routes depending on the type:

- **Acetylcholine:** is broken down by an enzyme, acetylcholinesterase.
- **Amino acids (glutamate, GABA, glycine):** are taken up by a pump on the earlier neuron or by a neighboring glial cell and reused.
- **Serotonin, dopamine, norepinephrine and epinephrine:** go back into the neuron that released them (reuptake).
- **Neuropeptides:** are broken down by enzymes called peptidases.

This is where the medications mentioned in your research notebook come in. [OpenStax Psychology 3.2](https://openstax.org/books/psychology-2e/pages/3-2-cells-of-the-nervous-system) says that reuptake inhibitors do not bind to receptors: they stop the neurotransmitter from being taken back up, so it stays active in the synapse for longer. The examples the page gives are the SSRIs (selective serotonin reuptake inhibitors), such as Prozac, Paxil and Zoloft, used in depression.

**What the textbooks do not say:** A&P does not give the transmission time in milliseconds, and neither one details what each neurotransmitter does in behavior beyond a summary table (step 7). The word **oxytocin** does not appear in either page, and so oxytocin stays out of this guide; it is treated in Guide 2, step 2, with the Anatomy 17.3 textbook.

**Test yourself:** if a drug blocks the reuptake of serotonin, what happens to the amount of serotonin in the cleft, and why is that not the same as the drug "manufacturing" serotonin?

## 4. The receptor decides the effect

The same neurotransmitter can excite a neuron or inhibit it, and the receptor decides which. [OpenStax A&P 12.5](https://openstax.org/books/anatomy-and-physiology-2e/pages/12-5-communication-between-neurons) separates two types of receptor:

- **Ionotropic:** a channel in the membrane that opens when the neurotransmitter binds. The page's examples are the nicotinic receptor and the glycine receptor.
- **Metabotropic:** a set of proteins (receptor, G protein and effector protein) that does not open a channel directly, but produces metabolic changes inside the cell. This generates "second messengers", such as cAMP and IP3, which can open or close channels or change how genes are read.

The effect of each ligand on the cell's voltage is described this way on the page:

- **EPSP:** excitatory postsynaptic potential, which pushes the membrane "toward the threshold".
- **IPSP:** inhibitory postsynaptic potential, which pushes the membrane "away from the threshold".
- General rule on the page: depolarizing usually comes from Na+ or Ca2+ entering, and hyperpolarizing from K+ leaving or Cl- entering.
- Glutamate receptors depolarize; GABA and glycine receptors hyperpolarize.
- In two cases the effect depends on the receptor: for acetylcholine, nicotinic receptors depolarize and muscarinic ones can depolarize or hyperpolarize; for dopamine, D1 receptors depolarize and D2 receptors hyperpolarize.

**Analogy (not from the source):** the neurotransmitter is the same key and the receptor is the door it goes into: in one door it turns on the light (excites), in another it switches on the air conditioning (inhibits). The analogy fails because a key does not change shape, whereas one and the same molecule really does bind to receptors from different families.

**This is the basis of the question you asked about "mGlu5 17% higher in men".** mGlu5 is a metabotropic glutamate receptor, which means: it is not glutamate's fast channel, it is a receptor that adjusts the cell from the inside. A 17% difference says there is more of that receptor available (or that it binds differently to the tracer used in the measurement), and does not on its own say what the person feels. Guide 2, steps 4 and 5, takes that reading apart step by step.

**What the textbook does not say:** A&P does not explain how each type of receptor is chosen for each neurotransmitter beyond the key-and-lock picture, and does not tie the ions of the EPSP and IPSP to specific names. The characterization of mGlu5 as metabotropic does not come from an undergraduate textbook; Guide 2, step 4, anchors it in review sources (which are not textbooks).

**Test yourself:** why is saying "GABA is the neurotransmitter that calms" incomplete? And, using dopamine, explain how the same molecule can have opposite effects.

## 5. Adding up inputs: why a neuron fires or not

A neuron usually receives excitatory inputs (EPSPs) and inhibitory inputs (IPSPs) from several places, and, as step 2 shows, it only fires an action potential if the sum takes the membrane to the threshold (the number of inputs is my own knowledge, which the textbook does not give). [OpenStax A&P 12.5](https://openstax.org/books/anatomy-and-physiology-2e/pages/12-5-communication-between-neurons) calls this **summation** and describes two types:

- **Spatial:** inputs from different places on the neuron combine.
- **Temporal:** several action potentials from the same cell arrive at the same point, one after the other, and combine.

The page says the sum happens at the axon hillock (or at the initial segment, in sensory neurons) and that the two types "can act together". This connects to step 2: after the sum there are only two possible responses, fire (all or nothing) or do not fire.

**Analogy (not from the source):** a two-pan scale with a weight limit. Each EPSP puts a coin on the pan that triggers, each IPSP takes one off; only when the pan reaches the limit does the alarm sound. The analogy fails because on a scale the weight stays put, whereas the effect of an EPSP on the membrane does not last forever (this is my own knowledge, the textbook does not give the duration), which helps explain why summation in time matters.

From here comes the idea the simulator uses later: what changes when a receptor is more or less present is, in short, how much each input weighs in this sum. That bridge is my proposed reading, and not a fact from the textbooks.

**What the textbook does not say:** A&P gives no numbers (how many millivolts each EPSP is worth) and no duration for an EPSP. The open chapter from the University of Washington on summation (uw.pressbooks.pub/synapses) serves as didactic support, but its page carries no book title, authors or license, and so it does not go in as a formal reference for the thesis.

**Test yourself:** a neuron receives 5 EPSPs and 3 IPSPs at the same time. Can you say whether it fires? What would you need to know to answer?

## 6. From one neuron to millions: the excitation/inhibition balance

The textbooks in steps 1 to 5 describe one neuron and one synapse. What a brain simulator does is repeat that logic for enormous groups of neurons, and that is where the idea of the **excitation/inhibition (E/I) balance** appears: how much of a region's activity pushes toward firing (glutamate) and how much pushes toward not firing (GABA), according to the effects in step 4.

Three important warnings, all coming from the research notebook and not from a textbook:

- **E/I is not a direct measurement.** In the notebook, the E/I estimates by magnetic resonance spectroscopy (MRS) show that the static ratio is disputed: the "GABA+" signal includes other molecules besides GABA, and "Glx" adds glutamate and glutamine.
- **The 1/f slope of the EEG** (the way power falls with frequency) is used as an E/I indicator, but the notebook records a review that does not consider it a reliable predictor, and the state of wakefulness confounds the measure.
- **PET** measures available receptors and how the tracer binds, not the amount of neurotransmitter nor what the person feels.

None of these three sentences is a textbook fact; the sources and conditions of each are in the [research notebook](00-research-notebook.md), in the MRS/E-I and fundamentals sections, and Guides 3 (how it is measured) and 7 (the model and its limits) rewrite them more slowly.

**Analogy (not from the source):** think of an intersection with several traffic lights: if almost all turn green the traffic takes off, if almost all turn red it stops, and what matters is the proportion. The analogy fails because the brain's traffic lights are not two fixed groups: the effect depends on the receptor (step 4) and on the sum (step 5).

**Where this continues:** Guide 3, step 5, defines E/I and shows why it is measured indirectly; Guide 7 explains what a neural mass is and why the simulator uses equations for groups of neurons and not for isolated neurons. Neither is a textbook fact: they come from papers, with the reading level marked.

**Test yourself:** if two people have the same measured level of glutamate, why does that not guarantee the same E/I? (Hint: reread steps 4 and 5.)

## 7. From neurotransmitter to behavior: what the textbook supports

[OpenStax Psychology 3.2](https://openstax.org/books/psychology-2e/pages/3-2-cells-of-the-nervous-system) has a table with seven neurotransmitters, what each one "is involved in" and its possible effect on behavior. It is the simplest bridge between step 4 and what people feel, and it is deliberately a summary:

| Neurotransmitter | Involved in | Possible effect on behavior (according to the page) |
| --- | --- | --- |
| Acetylcholine | Muscle action and memory | More alertness and better cognition |
| Beta-endorphin | Pain and pleasure | Less anxiety and less tension |
| Dopamine | Mood, sleep and learning | More pleasure and less appetite |
| GABA | Brain function and sleep | Less anxiety and less tension |
| Glutamate | Memory and learning | More learning and better memory |
| Norepinephrine | Heart, intestines and alertness | More alertness and less appetite |
| Serotonin | Mood and sleep | Modulated mood and less appetite |

The same page defines **agonist** (imitates a neurotransmitter at the receptor) and **antagonist** (blocks or hinders its normal action), with two examples: Parkinson's disease, linked to too little dopamine and treated with dopamine agonists, and certain symptoms of schizophrenia, linked to excess dopamine and treated with antipsychotics, which act as dopamine antagonists. It also says that LSD is very similar to serotonin and acts on the same neurons and receptors.

**Read the table with care.** The right-hand column is the summary of an introductory textbook and not a map of cause and effect: a feeling does not come from a single molecule, and the research notebook shows that even the most used measures (PET, MRS, EEG) are indirect.

**What the textbook does not say:** the page does not cover oxytocin or any neurotransmitter outside these seven, and does not explain how beta-endorphin or the others act at the molecular level. It also does not link brain regions to emotions. The complete example of an emotion, fear, from the regions to the body, is in Guide 2, step 3, with textbook pages.

**Test yourself:** the table says dopamine and serotonin are both linked to mood and to less appetite. What does that let you conclude about a person's sensation of pleasure, and what does it not let you conclude?

## 8. What science still does not explain

The guide goes from the cell to behavior, and there is a step where the bridge does not close: nobody can, today, start from the activity of neurons and say which sensation the person has. This sentence is my own balance of what the sources of this guide (and of the notebook) allow me to claim, and not a quotation from a source.

What steps 1 to 7 leave standing, in order:

1. The textbooks describe **mechanisms** (pulse, synapse, receptor, summation) and a table of **possible effects**. The middle of the path is missing: how millions of sums become an emotion.
2. The measures the project uses (PET, MRS, EEG) see **receptors, substances and waves**, and not released neurotransmitter or feeling. The notebook details each limit.
3. The numbers for conditions (autism, bipolar disorder, borderline, Down syndrome) come from few studies, from small samples and, in the case of Down syndrome, from indirect measures and from mice. The notebook marks the reading depth of each one.
4. Oxytocin, which your initial question mentioned, has a textbook source in Guide 2, step 2 (tied to childbirth and milk; on bonding the textbook only says it is "thought to" contribute). The notebook did not find a validated PET tracer for it in humans (a limit of my search, and not proof that none exists).

For the simulator this means: it will show how changes in parameters (for example, the strength with which inputs weigh in the sum) change the activity of groups of neurons, and it will not claim what someone feels. That is a project decision of mine, for you to accept or change.

**Test yourself:** write one sentence your future thesis can claim about the relation between a receptor and a feeling, and one it cannot.

## Comprehension test

Answer without looking at the text and then check. The answer key summarizes what each step says, and adds nothing new. If you get stuck on a question, the point where you got stuck is the part of the guide to rewrite, and it is worth telling me which one it was.

- Answer key for steps 1 to 4
  - **Step 1:** without myelin, the matter becomes less white (the color comes from myelin) and the pulse travels more slowly, because it loses saltatory conduction between nodes.
  - **Step 2:** the pulse does not arrive weaker because every action potential reaches the same peak (+30 mV) and, according to the textbook, what grows with a stronger stimulus is the number of pulses, not their size (how the pulse is sustained along the axon is not detailed by A&P in the parts read). A -60 mV signal that does not reach the threshold (about -55 mV) does not generate an action potential.
  - **Step 3:** blocking reuptake leaves more serotonin active in the cleft for longer; the drug does not manufacture serotonin, it only stops it from being taken back up.
  - **Step 4:** "GABA calms" is incomplete because the effect depends on the receptor, and dopamine shows this: D1 receptors depolarize and D2 receptors hyperpolarize.
- Answer key for steps 5 to 8
  - **Step 5:** with 5 EPSPs and 3 IPSPs you cannot say, because you would need to know how much each input weighs, where it arrives from and at what moment; the textbook gives no numbers for this.
  - **Step 6:** the same measured glutamate can coexist with different receptors and different sums; for this reason the level of a substance does not fix the E/I.
  - **Step 7:** the table lets you say that dopamine and serotonin are linked to mood and appetite, but it does not let you conclude which sensation the person has, nor which molecule it comes from.
  - **Step 8:** one sentence the thesis can claim is, for example, that the effect of a neurotransmitter depends on the receptor, with the A&P examples; one it cannot is that a more abundant receptor "causes" a feeling.

## Glossary

| Term | What it is, in plain words | Step |
| --- | --- | --- |
| Neuron | Cell that carries the electrical signal | 1 |
| Soma | Cell body of the neuron | 1 |
| Dendrites | Branches that receive most of the input | 1 |
| Axon | Fiber that carries the pulse to the target | 1 |
| Myelin | Fatty layer that insulates the axon and speeds up the pulse | 1 |
| Glia | Support cells of the neurons | 1 |
| Action potential | All-or-nothing pulse that runs along the axon | 2 |
| Threshold | Voltage (about -55 mV) from which the neuron fires | 2 |
| Depolarization | The inside voltage rises, toward the threshold | 2 and 4 |
| Hyperpolarization | The inside voltage falls, away from the threshold | 2 and 4 |
| Synapse and synaptic cleft | Point of contact between two neurons and the gap between them | 3 |
| Neurotransmitter | Molecule that carries the message across the cleft | 3 |
| Receptor | Protein that receives the molecule on the other side | 3 and 4 |
| Reuptake | The neuron takes the neurotransmitter back up | 3 |
| Ionotropic and metabotropic | Receptor that is a direct channel, or receptor that acts inside the cell | 4 |
| EPSP and IPSP | Potentials that push toward firing or toward not firing | 4 and 5 |
| Summation | Sum of inputs in space or in time | 5 |
| Agonist and antagonist | What imitates a neurotransmitter at the receptor, or blocks it | 7 |
| E/I | Balance between excitation and inhibition of a region | 6 |

Terms such as gain, affinity, BPND, power spectrum and voxel come in Guide 3, together with the measures (PET, MRS, EEG).

## Sources and limits

Pages opened and read in full by my page reader (which returns a summary of the text, not the raw text, so check an exact number in the book before reusing it in the thesis):

- [OpenStax Anatomy and Physiology 2e, 12.1: Basic structure and function of the nervous system](https://openstax.org/books/anatomy-and-physiology-2e/pages/12-1-basic-structure-and-function-of-the-nervous-system)
- [OpenStax Anatomy and Physiology 2e, 12.4: The action potential](https://openstax.org/books/anatomy-and-physiology-2e/pages/12-4-the-action-potential)
- [OpenStax Anatomy and Physiology 2e, 12.5: Communication between neurons](https://openstax.org/books/anatomy-and-physiology-2e/pages/12-5-communication-between-neurons)
- [OpenStax Psychology 2e, 3.2: Cells of the nervous system](https://openstax.org/books/psychology-2e/pages/3-2-cells-of-the-nervous-system)

Cited in step 1, opened and read: [NIH Catalyst, "The Other Brain"](https://irp.nih.gov/catalyst/22/3/the-other-brain). The page speaks of about 100 billion neurons and "many more" glial cells, without giving a glia number, and cites the functions of oligodendrocytes, astrocytes and microglia.

Limits of the guide, in a single list:

- Each "what the textbook does not say" lists what one page was silent about; that does not prove the subject is not in another chapter of the same book.
- The analogies are mine and have their failure noted; do not cite any of them in the thesis.
- Steps 6 and 8 depend on the research notebook, and not on a textbook; Guides 3 and 7 redo them with paper sources.
- I am not a real lay reader: the review of the difficult points only counts with your reading. Mark where you get stuck.

## Connections with the other guides

- **Continues in:** Guide 2 (hormones, oxytocin, fear from body to feeling, mGlu5 and how to read a PET number) and Guide 3 (how each measure is made).
- **Terms that return:** ionotropic and metabotropic receptor (Guides 2 and 7), E/I (Guides 3, 4 and 7), summation (Guide 7, where it becomes the model's gain parameter).
- **Map of all guides:** see the end of Guide 6.
