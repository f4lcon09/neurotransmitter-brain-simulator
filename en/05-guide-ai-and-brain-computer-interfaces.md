# Guide 5: AI and brain-computer interfaces (the axis of the thesis)

## How to read this guide

Guides 1 to 4 explained the brain and the measures. This guide deals with the other side of your thesis (TCC): how AI reads these signals and what has already been demonstrated in people. It follows the same format: facts with source and reading level, **Analogy (not from the source)**, **What cannot be said** and **Test yourself**.

Three warnings before starting:

- Steps 1 to 4 come from the research notebook, with no new articles, so they are no more certain than the notebook. Step 5 (prostheses) comes from two new searches in OpenAlex; Hargrove 2017 was read in text; Flesher 2021 and Okorokova 2018 were read in passages (on 31/12), and the other two only by abstract or metadata. The three speech studies (Willett, Card, Wairagkar) were read in open text in passages, and the notebook asks that the numbers be checked against the text before they go into the thesis.
- Livezey 2020, Guetschel 2024, Pun 2024 and Lavazza 2025 were read in passages on 31/12 from the PDFs in the folder (abstract, methods and the sections where I checked each claim; not page by page); Livezey (arXiv v1, May 2020) and Pun (bioRxiv preprint, March 2024) are versions earlier than the journal's, and the version cited is marked on each line.
- On Neuralink, the notebook **has no peer-reviewed primary article**. What exists is press and company information, and this guide keeps the two apart.

The definitions of EEG, PET and MRS are in Guide 3.

## 1. What a brain-computer interface is and what AI does in it

A brain-computer interface (BCI) reads a signal from the brain, translates it and uses it to control something: a cursor, a prosthesis, a text, a voice. The chain, in steps:

1. **Signal:** what the sensor records. In the most advanced systems in the notebook, it is firing of neurons in the motor cortex, read by microelectrode arrays inside the cortex. In EEG ones, it is the summed activity at the surface (Guide 3, step 2).
2. **Features:** numbers extracted from the signal, such as the firing rate of each electrode or the power in a frequency band.
3. **Decoder:** the machine learning model that maps the features to an output (a word, a movement).
4. **Output and feedback:** the text, voice or movement appears, and the person sees or hears the result, which lets them adjust what they try to do.

The notebook sums up the central point: in the most advanced systems today, the signal is firing activity in the motor cortex and the AI translates that pattern into language or movement, from one participant per study, and **none decodes feeling**. What is decoded is intention of movement or speech.

ALS, mentioned in the studies, is a disease that degenerates the neurons that command the muscles (this definition is my own knowledge and is not in the notebook): the person can think the speech but does not produce it clearly, and the BCI picks up the signal before the muscle.

**Analogy (not from the source):** it is like an interpreter who hears only the murmur of the audience (the signal) and tries to say what the audience wants to ask. The closer to the speaker, the better they understand. The analogy fails because the interpreter learns the language once, and the decoder has to be recalibrated when the signal changes (step 2).

**What cannot be said:** that AI "reads minds". In the notebook's studies it translates a person's motor activity, trained with that person's data, into a language or movement output.

**Test yourself:** which part of the chain would you swap to go from an invasive system to an EEG one, and what do you expect to happen to the quality of the signal?

## 2. Decoders: from signal to command

What the notebook's literature says about the model in the middle of the chain:

| Source | Type and reading | What it says |
| --- | --- | --- |
| [Livezey 2020](https://doi.org/10.1093/bib/bbaa355) | Review; read in passages in the arXiv v1 version (May 2020), earlier than the journal's | Covers feedforward, convolutional (CNN) and recurrent (LSTM, GRU) networks; inputs from neural firing to fMRI; says deep learning has often surpassed linear methods, but gives no numbers, and that in fMRI and fNIRS there are examples where it did not. Challenges stated: limited amount of data (with little data, hand-made features can win), interpretability, signal change between days (for example, a small electrode shift) and computation time in real time (a cited LSTM+CNN decoder worked at 100 ms, a simpler one under 25 ms) |
| [Guetschel 2024](https://doi.org/10.1088/1741-2552/ad8962) | Review; read in passages (PDF in the folder, not checked whether it is the journal's final version) | 81 articles on deep representation learning in EEG; most use transfer learning; there is no standard benchmark nor a foundation model adopted by the community. The abstract says 31 articles with autoencoders and the body of the text says 34 (checked in both places), so the number should be used with caution |
| [Pun 2024](https://doi.org/10.1038/s42003-024-06784-4) | bioRxiv preprint (March 2024), read in passages | The performance of intracortical BCI degrades when the relation between intention and neural activity changes relative to the decoder's training. The study proposes an instability measure computed from the neural signal alone, with no intention labels, and tests it on two BrainGate2 participants (142 and 28 days, fixed decoders): Pearson correlation 0.93 and 0.72 with cursor performance. It helps decide when to recalibrate, and does not propose a more robust decoder; n = 2 |
| [Merk 2022](https://doi.org/10.1016/j.expneurol.2022.113993) | Review (PMC accepted manuscript, read in passages on 31/12; topic checked: feature extraction, models, cross-validation and generalization) | Machine learning to decode brain states in adaptive deep brain stimulation: feature extraction, common models and good training and testing practices so that the result generalizes in the clinic |

The lesson in common is that the decoder is not the problem on its own: the **signal changes** (the electrode shifts, the relation between intention and activity changes), and that is why Livezey and Pun point to the same fragility.

One new term: *transfer learning* (which the notebook does not define; the definition is mine) is reusing a model trained on data from several people or tasks to start from a better base in a new person, who has little data.

**Analogy (not from the source):** a decoder is like a translator who learned one person's accent in a week of conversation and, on a day when the speaker is hoarse, makes more errors. The analogy fails because the brain's accent changes for physical reasons (the electrode) and because of changes in how the person tries to speak.

**What cannot be said:** that one type of network is "the best". Livezey says the deep one has surpassed the linear, without numbers, and Guetschel says there is no standard benchmark to compare.

**Test yourself:** why does the lack of a standard benchmark in EEG make it hard to compare two published decoders?

## 3. Speech and communication: what has been demonstrated in people

Three studies from the notebook, read in open text in passages (abstract, participant, main results and limitations). The numbers come from the passage reading and need to be checked against the text before they go into the thesis.

| Study | What was done | Main result | Stated limit |
| --- | --- | --- | --- |
| [Willett 2023](https://doi.org/10.1038/s41586-023-06377-x) | Four microelectrode arrays (two in area 6v, the ventral premotor cortex, and two in area 44, part of Broca's area) in a person with ALS who cannot speak intelligibly; the neural firing of attempted speech becomes text | Word error rate of 9.1% with a 50-word vocabulary and 23.8% with 125 thousand; 62 words per minute, 3.4 times the previous record (natural speech is about 160) | One participant; with a large vocabulary, still an error on almost a quarter of the words |
| [Card 2024](https://doi.org/10.1056/NEJMoa2314132) | 256 intracortical electrodes in the left precentral gyrus of a 45-year-old man with ALS; text read aloud in a synthesized voice similar to his voice before the disease | 99.6% accuracy (50 words) on the first day, after 30 minutes of data; 90.2% with 125 thousand words on the second day; 97.5% in free conversation over more than 248 hours across 8.4 months | One participant; case study |
| [Wairagkar 2025](https://doi.org/10.1038/s41586-025-09127-3) | 256 microelectrodes in the ventral precentral gyrus; the voice is synthesized instantly, with closed-loop audio feedback, and the participant modulates intonation and sings short melodies | Lay listeners transcribed the synthesized voice with a median word error rate of 43.75%, versus 96.43% for the participant's residual dysarthric speech | One participant with ALS who still vocalized in a limited way |

**Word error rate** is the fraction of decoded words that are wrong; 9.1% means that, on average, about one word in eleven comes out wrong (my own calculation, from the notebook's number).

The notebook links the performance to two neural facts that Willett reports: the tuning for the speech articulators (tongue, lips, jaw) is **mixed in space**, so a small region of cortex is enough, and the detailed representation of phonemes **persists years after paralysis**.

The notebook also cites a neuropsychiatry review: [Oganesian 2024](https://doi.org/10.1038/s44222-024-00177-2), which deals with decoding the state of symptoms and using it as feedback to adjust deep brain stimulation in a closed loop, and points to the limit that many devices do not record the whole network. This review (Nature Reviews Bioengineering, PMC accepted manuscript) was read in passages on 31/12: the topic and the whole-network limit match (it discusses distributed network biomarkers and devices that cannot record across a network); it brings no new data.

**Analogy (not from the source):** it is like installing a microphone inside a room where the person still tries to speak softly: the system does not need the mouth to work, only that the speech plan still exists in the cortex. The analogy fails because the system does not hear "the thought", but the motor attempt to speak.

**What cannot be said:** that these systems work in anyone. The three studies have one participant each, and the results are from laboratory conditions described in the articles.

**Test yourself:** why does 97.5% accuracy in one participant, in free conversation, not allow predicting the accuracy in another person with another disease?

## 4. Neuralink: what the company reported and what is not yet reviewed literature

The notebook **has no peer-reviewed primary article** with the results of Neuralink's trials. The OpenAlex search found commentaries, overviews and ethics ([Lavazza 2025](https://doi.org/10.3389/fhumd.2025.1553905), conceptual analysis, read in passages: notes that important updates were communicated through social media and that the first trial was only registered at ClinicalTrials.gov on 21/05/2024; [Drew 2024](https://doi.org/10.1038/d41586-024-00304-4), a Nature news item), and not a primary report. This is a limit of my search, and not proof that no publication exists.

What exists, in press and announcements, and should be treated as **company information or a press report**:

- Reuters reported that Neuralink had 21 participants enrolled in trials worldwide, up from 12 in September, and that the implant has been tested in people with spinal cord injury, who use it for a cursor, games and browsing ([Reuters via Yahoo](https://www.yahoo.com/news/articles/elon-musks-neuralink-says-21-183038116.html)).
- The company says some participants went past 10 bits per second, against 8 to 10 bits per second for a mouse in people without motor limitation, and that it opened a speech trial called VOICE ([press summary](https://mezha.ua/en/news/neuralink-telepathy-2-years-of-tests-308110/)).
- After the first surgeries there were changes to the implant and the procedure to reduce signal loss from displacement of the electrode threads (same summary); the medical press describes that the team compensated for part of this by changing the signal processing algorithms ([MDLinx](https://www.mdlinx.com/article/new-neuro-tech-lets-patients-type-talk-and-game-with-only-their-thoughts-early-trial-results-and/2EXSH3FUkrYWGBa5e9vspP)).
- In the United Kingdom, seven patients were operated on between October and December 2025 in the GB-PRIME study, to evaluate safety and function ([UCLH](https://www.uclh.nhs.uk/news/seven-gb-prime-patients-now-participating-neuralink-trial)).

The press links came from the notebook and were not reopened now; treat the numbers as reports. **Bits per second** is a measure of information rate, and comparing it with the words per minute of the speech studies requires converting both to the same unit, which the notebook has not yet done.

The third item is the one that matters most for the thesis. The connection is mine, and not from the sources: electrode displacement is the same kind of problem that Livezey 2020 lists as signal change between days, and that Pun 2024 describes for the relation between intention and activity (step 2).

**Analogy (not from the source):** it is like comparing two carmakers, one that shows in a paper each measurement of the car and another that only gives announcements. The announcements may be true, but the reader cannot check how they were measured. The analogy fails because an announcement can also be exact, and the lack of a paper is a limitation for whoever checks.

**What cannot be said:** that Neuralink "does" something better or worse than the academic systems. There are, in the notebook, no company metrics in the same unit as the articles.

**Test yourself:** what three things would you ask for in a Neuralink paper to be able to compare it with Card 2024?

## 5. Link to the simulator and limits for the thesis

**What the notebook already has about the link.** The executor (the simulator) goes from the rung of receptors to a signal comparable to that of EEG. An AI decoder does the reverse path: it reads the signal and estimates what the circuit is doing. Since a decoder needs data with known ground truth to be tested, and invasive human data are rare and expensive, the notebook raises the hypothesis of using synthetic signals from the simulator with controlled parameters (for example, more or less inhibition) to see whether the decoder recovers the parameter and how much noise it tolerates. The notebook calls this a **working hypothesis, not a result**.

What would need to be checked before using the idea: whether the synthetic signals of a neural mass model are realistic enough for this test. This depends on resolving the gaps in Guides 3 and 4: the relation between aperiodic slope and the balance of excitation and inhibition is contested, and the parameters per condition have uncertainty. **Update of Dec 30, 2026 (Guide 7):** the simulator's signal today has about 95% of its power in alpha at experimental rest, lacks the 1/f background of real EEG and, in deep sleep, locks the network in a way the reference paper does not show. That is, it is cleaner than a real signal, and a decoder that works on it is **not** validated for people.

**What the notebook does not yet cover (gaps for the thesis):**

1. **Prostheses.** You mentioned prostheses in the thesis, and the notebook's studies are about speech and communication. The notebook had no study of an arm or movement prosthesis when this guide was written; I did a first search (the studies also entered the update section of Guide 6) (OpenAlex, 2012 onward), with one study read and another only identified. [Flesher 2021](https://doi.org/10.1126/science.abd0380) (Science; I read passages in PubMed Central and, on 31/12, the May 2019 bioRxiv preprint, also in passages; the 20.9 s to 10.2 s median and the 88-channel arrays match the preprint, and the Science version was not compared line by line): one participant, a 28-year-old man with a cervical spinal cord injury; two arrays with 88 electrodes in total in the motor cortex decode movement intention and two arrays with 32 electrodes in total in the somatosensory cortex (area 1) evoke a sensation of touch by microstimulation. With the stimulation, the median time of successful trials in a clinical arm test fell from 20.9 s to 10.2 s, and most of the gain came from the grasp phase. Limits stated by the authors: a one-participant study, the participant saw the robotic hand in all trials (so the result does not isolate touch from vision) and only one stimulation scheme was tested. [Bouton 2016](https://doi.org/10.1038/nature17435) (Nature) appears in the search as a study of cortical control of movement in tetraplegia, but I only saw the title and keywords, without an abstract, so I do not describe results. For amputees (missing limb, with the signal taken from the muscles or nerves of the stump, and not from the cortex), a second search found, read only by abstract: [Hargrove 2017](https://doi.org/10.1038/s41598-017-14386-w), a randomized crossover trial with 8 transhumeral amputees who had undergone a nerve transfer surgery (targeted muscle reinnervation), in which EMG pattern recognition (the electrical signal of the muscle) outperformed direct control in two functional tests (p = 0.04 and p = 0.02) and 7 of the 8 preferred the former; and [Savitz 2025](https://doi.org/10.1097/sap.0000000000004273), a review that describes how pattern recognition and machine learning may come to replace the dependence on surgically amplifying the signal. Here the AI reads EMG from the stump, which is different from the BCI in the cortex of steps 1 to 3. [Okorokova 2018](https://doi.org/10.1088/1741-2552/aae398) (read in passages on 31/12) proposes a simple model for returning touch by nerve stimulation; it was fitted and evaluated against responses simulated by TouchSim (a simulator of touch fibers based on monkey data), and not tested in people.
2. **Primary Neuralink.** Look for a publication in a journal or a technical document from the company and compare metrics in the same unit.
3. **Numbers of the three speech studies** checked against the text.
4. **In-depth reading** of Livezey, Guetschel and Pun: done on 31/12 in passages (see the table in step 2); a page-by-page reading is still missing.
5. **Distinction between decoding intention and decoding state** (for example, the focus of Oganesian 2024 on symptoms): the notebook only shows the first with data in people.

Three decision rules of mine for the thesis, for you to accept or change:

1. Each performance number goes in with the study, the number of participants and the unit.
2. Company information stays marked as such, separate from a reviewed article.
3. The text says what the system decodes (motor or speech intention) and never suggests that it decodes feeling.

**Analogy (not from the source):** testing a decoder with signals from the simulator is like testing a spell checker with texts in which you planted the errors: you know the right answer. The analogy fails because the planted errors can be easier than the real ones, and the same holds for synthetic signals cleaner than those of a person.

**What cannot be said:** that a decoder that works on synthetic signals will work in people.

**Test yourself:** what does the hypothesis of using synthetic signals test well, and what can it not test?

## Comprehension test and answer key

- Answer key for steps 1 and 2
  - **Step 1:** going from invasive to EEG, what changes is the signal: instead of firing of neurons inside the cortex, the sensor records summed activity at the surface (Guide 3, step 2). Expecting a less detailed signal is an inference of mine, which the notebook does not measure.
  - **Step 2:** without a standard benchmark, two decoders are tested on different data and tasks, and the difference in result may come from the data, and not from the model (Guetschel 2024).
- Answer key for steps 3 to 5
  - **Step 3:** each study has one participant, with a specific disease and implant site, and the notebook itself marks this as a limit.
  - **Step 4:** example requests: number of participants and task, word error rate in the same unit as Card 2024, and how performance was measured over time (the notebook records that Card reported 8.4 months).
  - **Step 5:** it tests well whether the decoder recovers a parameter you control and how much noise it tolerates; it does not test whether the synthetic signals look like those of a person, which is an open gap.

## Sources and limits

The works in steps 1 to 4 come from the research notebook; Flesher, Bouton, Hargrove, Savitz and Okorokova (step 5) come from new searches and are not yet in the notebook. I checked 10 DOIs from steps 1 to 4 at Crossref: all resolve to the work cited, with no retraction recorded. Livezey's year follows the record (2020, online publication); the notebook calls it 2021, the year of the journal issue.

- Speech: [Willett 2023](https://doi.org/10.1038/s41586-023-06377-x), [Card 2024](https://doi.org/10.1056/NEJMoa2314132), [Wairagkar 2025](https://doi.org/10.1038/s41586-025-09127-3) (open text, read in passages; numbers to check in the text).
- Decoders: [Livezey 2020](https://doi.org/10.1093/bib/bbaa355) (arXiv v1, in passages), [Guetschel 2024](https://doi.org/10.1088/1741-2552/ad8962) (in passages), [Pun 2024](https://doi.org/10.1038/s42003-024-06784-4) (preprint, in passages), [Merk 2022](https://doi.org/10.1016/j.expneurol.2022.113993) (accepted manuscript, in passages), [Oganesian 2024](https://doi.org/10.1038/s44222-024-00177-2) (accepted manuscript, in passages).
- Neuralink: [Lavazza 2025](https://doi.org/10.3389/fhumd.2025.1553905) (in passages), [Drew 2024](https://doi.org/10.1038/d41586-024-00304-4) (news item); press and announcements cited in step 4.

Limits: this guide does not reassess the notebook's reading levels. Prostheses have one source read in text (Hargrove 2017), two in passages (Flesher 2021 as a preprint, Okorokova 2018) and two only by abstract or metadata (Bouton 2016, Savitz 2025), all in gap 1 of step 5. I checked at Crossref the DOIs of Flesher, Bouton, Hargrove, Savitz and Okorokova: all resolve to the work cited, with no retraction recorded. The analogies are mine; do not cite them. I am not a lay reader: mark where you get stuck.

## Connections with the other guides

- **Comes from:** Guide 3 (what EEG is and what it does not say) and Guide 7 (the simulator and its current limits).
- **For the thesis:** use the three decision rules of step 5 and, with them, the limits of Guide 7, section 4, when talking about synthetic signals.
