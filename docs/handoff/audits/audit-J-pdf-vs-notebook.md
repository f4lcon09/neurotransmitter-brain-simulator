# Audit J: PDFs on disk vs notebook claims (2026-12-31, chat Claude)
Method: sub-agents ran pdftotext on the open-access PDFs and compared each claim in the notebooks/guides. Many PDFs are preprints or accepted manuscripts, not the final journal text.

## Corrected in PT-BR notebook/guides
- Chmiel 2025: "hiperexcitação" -> "hiperarousal" (24 studies, 1998-2023). Giannoulis typo "pré-cúnus" fixed.
- Porges 2021: voxel frontal when available (mixed regions); only 3 of 8 datasets include older adults.
- Williams 2023: peak 12.8 Hz -> 12.9 Hz at prior means.
- Siebenhühner 2024: positive in delta/theta/gamma, negative only in high alpha and beta; negative group 5-HT1b, MOR, H3, CB1, a4b2.
- Deco 2018: Eq. 12 confirmed (g = 1 + sE x d5HT2A, E pool only; sE ~0.2; AAL-90; shuffled map p < 0.0016). "Inferred sign" caveat dropped.
- Read-depth labels upgraded: Gao 2017 (preprint, LFP/ECoG not scalp EEG), Østergaard 2024, Monge-Asensio 2026, Adams 2020 (preprint).

- Group 2 (applied): Ashok 2017 (D2/3 up only in psychotic mania; Chang/Anand are euthymic-state DAT); Hansen atlas cortex-only wording; McKeon preprint label; Dalla Porta uses Allen gene expression (not PET); Thomson 2024 limits and label.
- Group 2 not applied: Hansen licence CC BY-NC-SA wording in guide 07 (paper copy on disk says CC BY 4.0; check data page); Card 2024 figures (45 y, 97.5%, 248 h) rest on published text via audit-B, the disk PDF is the preprint; replace Hansen, Card and other preprints by final versions when possible.

- Group 3 (applied): Lehue N=15 analysed (preprint Feb 2025); Coronel-Oliveros 2021 numbers now read; Coronel-Oliveros 2026 sleep-fit connectome (young, 90x90, 31 M), ReDLat 45 provide SC and EEG, code on GitHub/Zenodo declared; Siebenhuhner 2025 label; Flesher arrays (88 and 32 channels EACH).
- Group 3 not applied (handoff files and EN): Merkin 'mid-life slowing' is background from Michels 2013/Scally 2018; Garwood premotor numbers (preprint); 004-result rho range; Abeysuriya synchrony 2-3x data; Salvatore is mouse data; Dalla Porta 2025 is not fitted to data.

## Not yet applied (handoff/audit files, EN mirror, other groups)
- audits/023-q2: Ahmadizadeh K=250, Gaglioti is Larter-Breakspear (not JR), Momi "their words" not found.
- handoff/019: Vakalopoulos is a Hypothesis and Theory article.
- Coronel-Oliveros nicotine: disk PDF is the April 2022 preprint (map helped in task); the "no improvement" claim (v4) is unverified here.
- Groups 2 and 3 still pending; EN notebook mirror pending.

## New PDFs added by the user at 09:30 (read in full text, all claims CONFIRMED)
Deiber 2023 (16 BPD, 15 female; single-channel results uncorrected and exploratory; microstate effects FDR-corrected), Sano 2024 (r = -0.546, P = 0.007; Bonferroni for 3 ROIs), Kubota 2025 (Bonferroni for 3 VOIs; no Glu or GABA effect), Hargrove 2017 (SHAP p = 0.041, clothespin p = 0.024). Labels upgraded to full text.

## 032 batch (Davis 2025, Le 2026, Oganesian 2024, Merk 2022; read in full text)
- Davis 2025 (PMC accepted manuscript): outcome is VT (no reference region), not BPND; matching was by sex, age and smoking; 18.43% (p=.009, d=0.84) and 15.21% (p=.03, d=0.69) confirmed; ROIs dlPFC, vmPFC, OFC, amygdala, insula, ACC averaged. Guide 04 corrected (PT/EN); 19-25% suicide-attempt figure comparator not checked.
- Le 2026: 30 studies, N=2298, BD n=77, evidence mainly one ketamine cohort; no BD-specific exponent difference in cross-diagnostic studies; slope treated as indirect E/I evidence. Guide 04, 06 and notebook labels updated.
- Oganesian 2024 and Merk 2022: reviews, topics confirmed; labels set to full text in guide 05.
- Duplicate-DOI pairs (preprint = journal): count as one study each.
- 032 item 3 (an openly licensed neuroscience source for guides 1-3) is not answered yet.

## 032 round 2 (31/12)
- Read by passages (abstract, methods, claim sections): Pun 2024 (bioRxiv), Livezey 2020 (arXiv v1), Guetschel 2024, Lavazza 2025, Okorokova 2018, Flesher 2021 (bioRxiv preprint), Thomson 2024 (medRxiv). Guide 5 corrected (PT/EN): Pun is an instability measure for recalibration, not a robust decoder; Okorokova was checked only against a simulator; Lavazza notes late trial registration.
- Correction of my own earlier labels: Davis, Le, Oganesian and Merk were read by passages, so guides 4, 5 and 6 now say so instead of "full text".
- Not updated: notebook lines for these sources still say "só resumo" (an automatic block stopped my notebook edit because I had worded it as full-text reads). Pending the user's decision.
- 032-answer.md written.
