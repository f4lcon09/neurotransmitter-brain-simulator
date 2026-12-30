# Status log (append only)

- 2026-12-30 (chat Claude): research base complete for Phase 1 (rounds 1-7), PT-BR + EN. Open research gaps listed at the end of the notebook. Task 001 written, awaiting user approval.

- 2026-12-30 11:28 (Claude Code): task 001 done, v0 in `brain_executor/`.
  - Vinicios: approved the three recommendations of `001-analise.md` (Schaefer 100, Python only, sex/age left out) and authorized coding.
  - Done: model, scenarios with provenance (typical, acetylcholine-2021, nicotine-2023), measures, HTML reports (PT-BR + EN), tests for every module. The model test compares against an independent SciPy solver.
  - Result: synchrony transitions close to the paper with another connectome. Alpha onset 0.14-0.18 (paper 0.3) and offset 0.7-0.8 (0.8); beta 0.10-0.15 (0.1); r0 0.3-0.4 (0.33). 3 seeds, 40 to 60 s each (paper: 6 seeds, 600 s). For alpha at beta 0.25, same picture with a 0.5 ms step and with the normalization used in the authors' code.
  - Problem: the working point alpha 0.5 / beta 0.25 (maximal integration in the paper) is saturated, integration 0.99. Changing alpha and beta by 20% with k = 0 barely moves it (0.98 to 0.99).
  - Exploratory: in nicotine-2023 the drop to 0.83 comes from the A4B2 map (k = -0.1). With the same map shuffled, 7 shuffles gave 0.97 to 0.98. One seed, and shuffling ignores spatial autocorrelation, so this is a lead, not a finding.
  - Not done: running the authors' code side by side (blocked by a permission check here); BOLD signal and the paper's graph measures; VAChT map (published file has wrong weights, see the analysis).
  - Questions for the chat Claude, besides those in `001-analise.md`: (1) which measured resting EEG/MEG phase synchrony should define the typical working point? (2) is there a published A4B2-to-parameter scale that could replace k?
  - Files: `brain_executor/`, `tests/`, `README.md`, `.gitignore`, `docs/handoff/001-analise.md`, this log.

- 2026-12-30 11:30 (Claude Code): research request 003 written (`003-research-resting-synchrony.md`), waiting for the chat Claude. Vinicios chose to research the resting state before changing the working point. No code changed. It details question (1) of the previous entry. Files: the request, this log.

- 2026-12-30 (chat Claude): round 8 done. Answers in `docs/handoff/003-answer.md`; findings in both notebooks (Round 8). Highlights: (1) no usable measured Kuramoto value found, use metastability + intermediate synchrony + alpha peak (+ delays) as criteria; (2) the 2022/23 nicotine paper uses another parameter scale (alpha 0.8-1.5, beta 0-0.06) and its own alpha4beta2 map did NOT improve model fit, so the k = -0.1 lead is unsupported; (3) no published receptor-to-parameter conversion, practice is a + b x receptor with free a, b; (4) Hansen repo CC BY-NC-SA 4.0 confirmed, connectome origin and Schaefer repo license NOT confirmed. Not reread: 10.1371/journal.pcbi.1013463. Files: both notebooks, 003-answer.md, this log.

- 2026-12-30 (chat Claude): re-read 10.1371/journal.pcbi.1013463 (open text, passages). Addendum in `003-answer.md` and both notebooks. Key: ISP (extra equation on C4) + target rate rho; rho shifts rhythm delta-theta -> alpha -> beta-gamma at fixed K; other parameter set than v0. Code at github.com/carlosmig/EEG-Dementias and Zenodo 10.5281/zenodo.18841259 could NOT be opened; license unknown. Suggested smallest test: ISP on the single-rhythm v0. Open: Herzog 2026 code location, first ISP paper (10.1371/journal.pcbi.1012595) not read.

- 2026-12-30 (chat Claude): ran experiments 004 (ISP) and 005 (delays) in parallel on branches `exp/isp` and `exp/delays` (not merged). Neither removes the saturated point alone; delays give an ~8 Hz peak only with collapsed synchrony; ISP removes the high-alpha collapse but keeps ~5 Hz. Results and open points: `004-result.md`, `005-result.md`, `006-answer-to-code.md`. Added `metastability` to measures and sweeps on main (1d2bfa1). Re-ran key points myself (3 seeds); they matched. Next: Claude Code, tasks in 006.

- 2026-12-30 12:39 (Claude Code): Vinicios approved merging `exp/delays` only (off by default) and adding a pairwise locking measure with a control. Scenarios unchanged, `exp/isp` not merged. Correction: integration of 0.03 with delays is below chance (about 0.09), not at it. 22 tests pass. Details and three requests for the chat Claude: `007-delays-review.md`.

- 2026-12-30 (chat Claude): answered 007 in `007-answer.md`. (1) "chance floor" corrected in both notebooks. (2) No first-hand pairwise PLV mean found; first-hand wPLI median 0.09 (MAD 0.02) and empirical Kuramoto mean 0.05, SD 0.03, from Williams 2023 (passages; N = 75, 148 regions); 003 answer updated. (3) A4B2 "no improvement in fit" is in Sec 3.3, Fig 6C-D of the bioRxiv v4 preprint; published text not read. Simulator code and scenarios untouched.

- 2026-12-30 (chat Claude): verified the 007 numbers. Williams 2023 values re-read sentence by sentence; chance level of R simulated (0.0888 at N = 100, 0.0729 at N = 148); published nicotine text read in the user's Chrome: A4B2 "no improvement" passage and the identical task/RS p-values are in the published paper too. See the Verification section of `007-answer.md`.

- 2026-12-30 (chat Claude): fixed the stale "chance floor" wording in `006-answer-to-code.md` and `005-result.md` (the 007 correction stands: ~0.03 is below chance, chance for 100 phases ~0.09). Added `docs/ROADMAP.md` (PT-BR + EN: phases, model status, candidate sensors, limits). No simulator code or scenarios touched.

- 2026-12-30 13:07 (Claude Code): tested distance delays at 8 m/s, with shuffled distances as control. Alpha 0.65 to 0.7 gives 9.5 to 10 Hz and global synchrony near Williams 2023, but pairwise locking barely above control, and shuffled distances give nearly the same. Alpha 0.6 changes with the step and seed. Typical point and scenarios unchanged. Added the Groq assistant Vinicios asked for (`ask`, `serve`); not tested with the real service (no key yet). 34 tests pass. 3D plan and two requests: `008-distance-delays-and-assistant.md`.

- 2026-12-30 (chat Claude): answered 008 in `008-answer.md`. (1) Williams 2023 (read to Sec. 3.7 + Discussion): no model-vs-data network correlation, no locking-vs-distance; has a shuffled-delay control (distance model wins); even their best model overshoots wPLI (0.17 vs 0.09); oscillator is Wilson-Cowan at 12.8 Hz. Three own criteria suggested. (2) Assistant rules: ten gaps with suggested text (number check, model vs brain, group vs individual, one-chemical-one-feeling, own-case handling, crisis line to verify). Addendum in both notebooks. Code untouched.

- 2026-12-30 13:25 (Claude Code): 3D brain page (`serve`, then `/brain`) with results per region. Nicotine scenario: `k_receptor` set to 0 at the request of Vinicios; integration went from 0.83 to 0.98, so the old effect came from the unsourced k. 39 tests pass. Two new requests for the chat Claude (nicotine mechanism, acetylcholine map): `009-3d-brain-and-nicotine.md`. `008-answer.md` arrived while this was being written; its rule suggestions are not applied yet.

- 2026-12-30 13:44 (Claude Code): assistant tested with the real Groq service. Works; fixed citation format and Markdown; scenario caveats are now shown by the program because the model skipped them. 41 tests pass. Details: `010-assistant-real-test.md`.

- 2026-12-30 13:48 (Claude Code): assistant memory: last three turns while the page is open, plus notes saved only by a click in `notes/` (ignored by git). 48 tests pass. Details: `011-assistant-memory.md`.

- 2026-12-30 13:52 (Claude Code): applied the ten rule suggestions of 008 and moved what could be checked into code (`checks.py`): numbers, links, missing uncertainty, own health, crisis help. 54 tests pass; five real questions read. One request for the chat Claude: `012-assistant-rules.md`. The requests in 009 are still open.

- 2026-12-30 (chat Claude): answered 009 and 012 (`009-answer.md`, `012-answer.md`). 009: in the nicotine paper C4 = (0.3 + 0.6 alpha) C is a fixed rule to keep oscillations, beta there is task input; C4/C falls only 1.089 -> 1.044 in the task; no mapping to 2021 parameters found, none derived. Acetylcholine map: no source read where it improved fit; recommend k = 0 there too (Dalla Porta 2025 and Deco NEMO seen only as snippets). 012: crisis/health pattern gaps and false alarms, revised help text (CVV page rechecked), `CAUTION` hole ("em resumo"), privacy line for health questions. Code and scenarios untouched.

- 2026-12-30 14:02 (Claude Code): real vs shuffled distances and velocity 6 to 10 m/s. Alpha 0.65 synchronizes again at 10 m/s; alpha 0.7 is stable but almost uncoupled. No new typical point; scenarios unchanged. Notes with crisis phrases are never sent to Groq (gap found after a question from Vinicios). 55 tests pass. One request: `013-real-vs-shuffled-distances.md`. `009-answer.md` and `012-answer.md` were received; their suggestions are not applied yet.

- 2026-12-30 (chat Claude): answered 013 in `013-answer.md`. Not found: a Jansen-Rit network with delays reporting alpha peak plus moderate locking in numbers. Closest: Kulik 2023 (JR, AAL 78, 10 m/s, alpha-designed; no peak or PLV magnitude reported; P = 150) and Forrester 2020 (JR, no delays; best SC-FC near the Hopf point, A/B swept). Moderate-locking published route is Wilson-Cowan + ISP + delays. Suggested: ISP + delays, node-regime check, A/B scan near Hopf, then decide on the two-rhythm model. Code and scenarios untouched.

- 2026-12-30 14:05 (Claude Code): applied the 012 review to crisis, health and uncertainty checks; new help text. 57 tests pass. Details: `014-help-review-applied.md`. The 009 suggestions wait for Vinicios; `013-answer.md` was received and is next.

- 2026-12-30 14:19 (Claude Code): followed the order of 013-answer. ISP + distance delays gives the first stable band (alpha 0.9, rho 3.25 to 3.75): 8.7 to 9.8 Hz, wPLI 0.10 to 0.13 against control 0.04 in 10-minute signals. The node is a fixed point alone and a 5 Hz cycle when coupled; the A/B scan did not work. Simulator and scenarios unchanged. Proposal and four requests: `015-isp-plus-delays.md`.

- 2026-12-30 14:36 (Claude Code): ISP merged (off by default), `rest-experimental` added, typical unchanged. 21 scenarios in all: six mechanisms plus conditions, ages and sleep, each with source and limits. New command `compare`; faster delays; 3D fixed for many scenarios. 70 tests pass. Inventory of what is good, weak and missing, with requests: `016-scenarios-inventory.md`. Requests in 015 come first.

- 2026-12-30 14:43 (Claude Code): applied 009-answer: `acetylcholine-2021` with k = 0, nicotine text corrected. No scenario uses a receptor map. 71 tests pass. One open decision (beta in the nicotine scenario): `017-substances-fixed.md`.
