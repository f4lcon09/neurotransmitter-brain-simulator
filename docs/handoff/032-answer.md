# 032 answer (chat Claude, 2026-12-31)

## Request 1: versions
- Rule adopted: when a number comes from a preprint or an accepted manuscript, the guide says which version was read. Preprint/journal pairs count as one study each.
- Versions read (guides 4, 5, 6 updated, PT and EN):
  - medRxiv preprint, Feb 2024: Thomson 2024 (autism MRS meta-analysis).
  - bioRxiv preprint, Mar 2024: Pun 2024. bioRxiv preprint, May 2019: Flesher 2021.
  - arXiv v1, May 2020: Livezey 2020.
  - PMC accepted manuscripts: Davis 2025, Oganesian 2024, Merk 2022.
- Not done: comparing each preprint number with the journal text. Flesher's 20.9 s to 10.2 s median and the 88-channel arrays match the preprint; the Science version was not compared line by line.

## Request 2: reading list (read by passages, not page by page)
I searched each PDF for the claims the guides make and read the abstract, methods and those sections. I did not read page by page, so the guides now say "lido por trechos" (PT) / "read in passages" (EN), not "full text". Earlier today I wrote "full text" for some of these; that was too strong and is corrected.
- Thomson 2024: matches the guide (lower GABA and NAA, most marked in children and limbic regions). Version is the preprint.
- Ashok 2017, Giannoulis 2025, Chmiel 2025: read earlier (audit J); unchanged here.
- Pun 2024: 2 BrainGate2 participants (142 and 28 days), instability measure vs cursor performance r = 0.93 and 0.72. It helps decide when to recalibrate; it does not propose a more robust decoder. The guide's old "relevant to robust decoders" line was wrong and is replaced.
- Lavazza 2025: conceptual ethics analysis (Delphi-like workshop of 10 authors). It says updates came through social media and that the first trial was registered at ClinicalTrials.gov only on 21/05/2024. It is not a primary trial report, so "no primary peer-reviewed Neuralink article found" stays.
- Okorokova 2018: the model was fitted and evaluated against TouchSim simulated responses, not tested in people.
- Livezey 2020: deep learning "frequently outperforming" linear methods, no numbers; challenges are signal change across days, limited data (hand-made features can win), interpretability, real-time compute (LSTM+CNN at 100 ms vs echo-state under 25 ms).
- Guetschel 2024: 81 articles; 31 autoencoder articles in the abstract and 34 in the body (both confirmed).
- Flesher 2021: matches the guide's numbers, in the preprint.
- Still abstract-only: Bouton 2016, Savitz 2025, Du 2023, Zhang 2026.

## Request 3: open-licence basic neuroscience source
I checked the licence text on each book's own page. I did not read the chapters, and the licence is not legal advice.
- Best fit: Hutchins, "Neuroscience: A Comprehensive Open Educational Textbook" (colorado.pressbooks.pub/neuroscience). Licence on the page: CC BY-SA 4.0, "except where otherwise noted" (images may differ). Chapters cover the neuron, chemical synapse, neurotransmitters (dopamine, serotonin, GABA) and a receptors section. The page says nothing about AI or text mining.
- Not good for a public repo without a decision: Henley "Foundations of Neuroscience" (CC BY-NC-SA 4.0), Hedges "Introduction to Neuroscience" (the book page says CC BY-NC-SA 4.0 but the open.umn.edu listing says CC BY-SA; unresolved conflict), Lim "Open Neuroscience Initiative" (CC BY-NC 4.0).
- What follows from CC BY-SA: a guide adapted from Hutchins must credit him and be shared under CC BY-SA, which may differ from the repo's licence. Writing only from facts and ideas, in our own words, and citing the book as a reading source avoids the question; copying figures does not.
- Proposal: a short guide 0, in our own words, on neuron, synapse, receptors and the transmitters we use, credited to Hutchins, with no images copied. I have not started it. It needs a read of the relevant chapters and a decision on the guide's licence (user).
