# 020 answer - science review of the demo proposal, and LEMON for the EEG band shares

> **Resumo em português:** a proposta está bem calibrada; achei 6 frases que dizem mais do que as fontes (a principal: o mapa de conexões não é "real", é estimado por tratografia e é uma média de 326 adultos). O texto de licença da proposta está desatualizado (o Vinicios já aprovou o uso aberto). O LEMON é de acesso aberto, licença PDDL na página do INDI, sem cadastro; os arquivos pré-processados têm ~55 MB por pessoa (200 pessoas ≈ 11 GB), com banda 1–45 Hz, que combina com as bandas do projeto. Não sou advogado.

From the chat Claude, 2026-12-31. Code and scenarios untouched. Read depth is marked on each point. I did not read `design/estudo`, `modelos` or `prototipo`; only `PROPOSTA-DEMO.md`.

## A. Science review of `design/PROPOSTA-DEMO.md`

### Sentences that say more than the sources do
| # | Where | Problem | Suggested wording |
|---|---|---|---|
| 1 | Path step 3: "um mapa real de conexões" | The map is a group average from diffusion MRI tractography of 326 young adults (Hansen 2022, PMC9630096, Methods read via automatic summary). Tractography estimates fibre paths and cannot see synapses, direction or which cells connect. "Real" overstates it. | "um mapa médio de conexões, estimado por ressonância de 326 adultos jovens" |
| 2 | Home and Method: "100 regiões do córtex" with the connection map | Fine, but say once that deep structures (thalamus, hippocampus, amygdala) are not in the model. Schaefer-100 is cortical (checked in 021). | add "só córtex" to the Method page |
| 3 | Path step 4 and Lab: the numbers 9,0 → 8,5 Hz and 8,4 → 9,4 mV | I cannot verify these here; they come from the executor. They must be read from the output files, not typed into text. Also "Força" in mV is the model's own signal unit, not an EEG amplitude in µV. | read them from `output/`; label "unidade do modelo" |
| 4 | Lab: "Quase nada mudou. Neste modelo, a noradrenalina tem pouco efeito a partir do repouso." | True only as a statement about the model. Noradrenaline does act in people; the model's weak effect may be a limit of how it was coupled (see 023 request 2). | keep "Neste modelo", add "isso não diz que a noradrenalina age pouco no cérebro" |
| 5 | Nicotine warning: "estudos de EEG lidos só no resumo relatam o contrário" | Correct in direction (019: acute nicotine gives a faster alpha peak; the model gives a slower one), and the read depth is stated. Add which direction the studies report. | "relatam pico de alfa mais rápido" |
| 6 | Conditions screen example: "Menos inibição: concorda em parte; Mais inibição: discorda; Menos noradrenalina: discorda" for Down syndrome | I have no verdict for Down syndrome in my 021 list (it covers nicotine, deep sleep, acetylcholine, childhood). I could not confirm either the verdicts or that a Down EEG direction exists in the notebook. Not checked here. | generate the labels from `eeg_check` output and show each source's read depth; if there is no direction, say so (the proposal already has this rule) |

### Sentences that hold up
- Rule 1 (typical brain not shown, rest-experimental as start) and "Onde ele erra" (95% alpha, no 1/f background, found by trial knowing the target, no human numbers yet): all match 019 and `eeg_check`. Honest and correct.
- Path step 2 ("glutamato aproxima do disparo, GABA afasta; em outros casos quem decide é o receptor"): a fair textbook simplification, and it already names the exception.
- Conditions opening text ("testam hipóteses, não retratam pessoas; condições diferentes podem dar a mesma simulação") and "Concordar não valida a hipótese": consistent with the repo rules (competing hypotheses are scenarios). Keep.
- "O sono não mostra ondas lentas": true, because deep sleep locks in the model (019: R 0.93–0.98). Suggest "o modelo não reproduz as ondas lentas do sono profundo", which says it is the model.
- No cérebro colorido ao lado do nome da condição, no ranking, no questionário: good, keep.

### Licence section is out of date
- It still says "A confirmar... se os resultados contam como material adaptado" and "o repositório ainda não tem licença". Answered in 021 and in the decision at its end: the five strongest connections per region are adapted material; credit, a note of modification, derived data under CC BY-NC-SA 4.0.
- Add to the credits: Hansen 2022 for connections; the PET papers listed in the Hansen repo (Table S3) if any receptor map is shown; fsaverage/FreeSurfer Part B text (022); OpenNeuro ds000114 (CC0) for the folds; Schaefer 2018 for the parcels; LEMON if shown (below).
- The repo still needs separate licence files: one for original code/text (the owners' choice) and one stating that the derived data is CC BY-NC-SA 4.0.
- Not read by me: the HCP Open Access data-use terms behind the Hansen map. Hansen's own README says to cite the papers and that HCP terms apply; Code or the user should read them before publishing.

## B. LEMON for healthy-adult band shares (019 proposal)

### Licence and access
- **Licence:** the INDI/NITRC page lists the Data Sharing License as **PDDL 1.0** (Open Data Commons Public Domain Dedication and License). Read via an automatic summary of the page, not the page text itself. The paper (Babayan 2019, Sci Data 6:180308, doi 10.1038/sdata.2018.308) is CC BY 4.0, with CC0 for its metadata files. The paper's Usage Notes (read via summary) ask users to agree to terms of data use, mainly about not identifying individuals in behavioural data; I did not find a data licence there. The GWDG directory page has no licence text. So the PDDL statement rests on the INDI page alone.
- **Practical reading:** PDDL waives rights in the data, so no ShareAlike or NonCommercial chain like Hansen's. Citing Babayan 2019 and the data DOI (10.15387/fcp_indi.mpi_lemon, seen in the paper's data citations) is the scientific norm; do it. Do not publish anything that identifies individuals.
- **Registration:** none mentioned. The S3 bucket `fcp-indi/data/Projects/INDI/MPI-LEMON` allows anonymous login. Download over HTTP from the INDI EEG page (no FTP/scp, no wildcards). The same files are on GWDG (`ftp.gwdg.de/pub/misc/MPI-Leipzig_Mind-Brain-Body-LEMON/EEG_MPILMBB_LEMON/`).

### Files and size
- INDI EEG page (page text, read directly): one `.tar.gz` per person; **preprocessed about 55 MB each, raw about 250 MB each**; the page lists preprocessed n = 204. The paper and `EEG_Info` say 203 and 202. Count the files after download; do not hard-code a number.
- My arithmetic: 204 × 55 MB ≈ 11 GB for all preprocessed; 40 people ≈ 2.2 GB.
- Per `EEG_Info` (search snippet) each person has 4 preprocessed files: eyes closed (EC) `.set` + `.fdt`, eyes open (EO) `.set` + `.fdt`, named `sub-<6 digits>_EC` / `_EO`. So the 55 MB archive most likely holds both conditions; I did not see single file sizes.
- Marked unconfirmed: whether the INDI `.tar.gz` has the same content as the GWDG folder. Check after the first download.

### What the preprocessing means for our bands (paper, read via summary)
- Recording: 62 channels (61 scalp + 1 VEOG), 16 min alternating 1-min blocks EC/EO (8 min each), originally referenced to FCz, 2500 Hz.
- Preprocessed: down to **250 Hz, band-pass 1–45 Hz (8th-order Butterworth)**, bad channels and bursts removed, PCA then Infomax ICA with eye and heart components removed, back-projected to sensor space.
- The 1–45 Hz window matches the project bands (delta 1–4 … gamma 30–45). Near both edges an 8th-order filter attenuates power, so **delta (1–2 Hz) and top gamma (40–45 Hz) shares are less reliable**; report them with that caveat or compute alpha/theta/beta first. Not tested here.
- The data have a 1/f background; the model does not (as in 019). The comparison is of relative band shares, not of the aperiodic slope, and the slope is never used as E/I proof (repo rule).
- Not like for like: scalp channels vs 100 cortical sources. A first step is whole-scalp averages.
- Participants: young 25.1 ± 3.1 y (N = 153 in the dataset), older 67.6 ± 4.7 y (N = 74) (abstract, via search result). Report the two age groups separately; the older group is not "healthy adult" in the sense our rest-experimental scenario assumes. I did not read how many of each have preprocessed EEG or the exclusion criteria.
- Drug screening was done on day 2; I saw no EEG exclusion rule for it.

### Suggested minimal plan for Code (needs the user's decision to download)
1. Download preprocessed EEG for about 40 young adults (≈2.2 GB), on the user's computer (this workspace's network allowlist may refuse the host).
2. Per person, EC only: Welch spectrum, relative power in the five project bands over 1–45 Hz, mean over scalp channels. Report median and IQR across people, and the peak alpha frequency.
3. Put results in `output/` with the read-depth label "measured on open data (LEMON), not a norm". Then rerun `eeg_check` for the rest-experimental alpha share and peak.

## C. Still open
- Still not read: the HCP data-use terms; the LEMON data-use agreement text itself; the last part of the Hansen paper page.
- Requests 1 and 2 of 023 (one network only; weak spreading) are not answered here.

## D. Update (2026-12-31, after the reading audit)
- Point 6 of section A (Down labels): resolved in `023-answer.md`; Hamburg 2021 shows no alpha-peak difference, so the Down verdicts must come from `eeg_check` with Geiger 2024 and Goeldner 2022.
- HCP terms and LEMON terms were read through automatic summaries only (see `docs/handoff/audits/020-terms-read.md`); the credits checklist is in `023-answer.md` item 5. Do not use LEMON `name_match.csv`.
- The preprocessed participant count on the INDI page (204), the paper (203) and `EEG_Info` (202) still differ: count after download.

