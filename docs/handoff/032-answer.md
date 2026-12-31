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

## Request 3: open-licence basic neuroscience source (corrected 31/12 after opening the chapters)
Licences below come from each page's own text. I opened two chapters in the browser; I did not read the book. Not legal advice.
- Candidate checked: Hutchins, "On Becoming a Neuroscientist" (colorado.pressbooks.pub/neuroscience; my earlier note used the wrong title). The book page says CC BY-SA 4.0 "except where otherwise noted". But the footer of the chapters I opened ("The Canonical Chemical Synapse", "Neurotransmitters: Dopamine") says "Copyright by Jim Hutchins. All Rights Reserved." So the licence of the chapters we would use is contradictory.
- Quality: both chapters are marked as unedited or in-edit first drafts; the synapse chapter is only a skeleton, and the dopamine chapter has student wording errors. It is not a reliable base for a guide.
- Decision: no guide 0 written from it. The licence must be clarified with the author (contact on the page) before any use.
- Other open books: Henley "Foundations of Neuroscience" (CC BY-NC-SA 4.0), Hedges "Introduction to Neuroscience" (book page CC BY-NC-SA 4.0, open.umn.edu listing CC BY-SA: conflict), Lim "Open Neuroscience Initiative" (CC BY-NC 4.0). All three would need a decision on the NC term for a public portfolio repo.
- Not checked: whether the OpenStax books are the problem because of their licence (they state CC BY 4.0 on their site, to be confirmed) or only because the public AI cannot fetch them; the question in 032 may need the Code side to say which.

## Decision (user, 31/12 09:48)
Stay with OpenStax for now; Vinicios will talk to Hutchins and other researchers later. No new guide 0.
- OpenStax Anatomy and Physiology 2e: its preface says CC BY 4.0 (remix and build upon allowed with attribution to OpenStax); its references page asks for the line "Access for free at <book page URL>" on every digital page view when redistributing, says "Textbook content produced by OpenStax", and says the OpenStax name and logo are not under the CC licence. Third-party material can differ ("except where otherwise noted").
- Not checked: the licence of the other OpenStax books that guides 1-3 cite (Psychology, Biology). Check each book's own preface before reuse.
- Note for the Code side: CC BY allows our own-words guides; keep the attribution line in the guides' source lists.
