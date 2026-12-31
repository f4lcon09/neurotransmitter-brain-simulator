# Audit H — external data and code chain (executor + demo)

Auditor: worker fork (range H). Not legal advice. Chrome tools were NOT used (permission request unanswered); everything below was read from cloned repos, downloaded files, PubMed full text and author-hosted PDFs. Nothing committed.

## Resumo (PT-BR)

- Quase tudo que 021/022 afirmaram bate com os arquivos reais: 326 pessoas HCP S900 (22–35 anos, 145 homens), pesos de consenso, texto da licença CC BY-NC-SA 4.0 do Hansen (similaridade 0,9931 com o texto SPDX; sem cláusulas extras), todo o texto da licença FreeSurfer Parte B, e todos os SHA-256 fixados em `cortex.py` / `atlas.py`.
- **Um comentário do código não se sustenta:** `cortex.py` linha 24 diz que o OpenNeuroDerivatives declara CC0 salvo indicação. O `dataset_description.json` do ds000114-fmriprep tem `"License": ""` (vazio). Só o dataset de origem (ds000114) é CC0. Trocar o comentário por: "licença do derivado não declarada; origem ds000114 é CC0".
- **Coronel-Oliveros 2021 não tem atrasos de condução nem velocidade.** O 8 m/s e os atrasos são adição nossa (fonte citada no código: doi 10.1016/j.neuroimage.2023.120318). A matriz do artigo é AAL-90 (cortical e subcortical); nós usamos Schaefer-100 só cortical.
- **Jansen-Rit 1995: NÃO LIDO NA ÍNTEGRA** (acesso fechado). Parâmetros conferidos só como citados por Coronel-Oliveros.
- Faltam nos créditos do site: frase de agradecimento do HCP e citações, Gorgolewski 2013 (ds000114), Esteban 2019 (fMRIPrep), Fischl 1999 + TemplateFlow, link da licença CC BY-NC-SA ao lado do Hansen. O repositório ainda não tem arquivo LICENSE.

## Table: external datasets and code

| # | Item | Used for | Licence (text read from file) | Pinned hash vs file | Read depth | Notes |
|---|------|----------|-------------------------------|---------------------|-----------|-------|
| 1 | Hansen 2022 `netneurolab/hansen_receptors` @ f8b41da (2022-10-27), `data/schaefer/sc_weighted.npy` | Connectome (100 cortical regions) | CC BY-NC-SA 4.0, LICENSE.md 437 lines, full | sc_weighted b111ff2f… **match**; A4B2 csv 7b5796cb… **match** | Licence: full text; paper: full text (PMC9630096 + repo PDF) | Diff vs SPDX CC-BY-NC-SA-4.0 (case/typography normalised): 0.9931; differences only in preamble, "considerations" URLs, CC0 closing sentence. Not diffed against creativecommons.org (403). |
| 2 | Hansen 2022 paper (Nat Neurosci) | Provenance of the matrix | n/a | n/a | Full text | 326 unrelated HCP S900, ages 22–35, 145 males; MRtrix3 multi-shell multi-tissue CSD, probabilistic tractography; cross-section multiplier = SIFT2 (Smith 2015, ref 112); consensus network after Betzel 2019 (ref 113); weights = mean log streamline count of non-zero edges, scaled 0–1. Data availability points to the repo. No Methods text on a conduction velocity. |
| 3 | Schaefer 2018 atlas, CBIG @ 10858c07… (fsaverage6 100Parcels_7Networks `.annot`, 1 mm Centroid_RAS.csv) | Region labels and centroids | CBIG LICENSE.md = MIT | lh/rh `.annot` and centroid csv **match** | Paper: full (author PDF; PMC returned empty). Licence: read | 1489 young adults (18–35), 100–1000 parcels, 7/17 networks (Yeo 2011-like). Centroid csv: 100 rows + header. The code only downloads it; if shipped, add the MIT notice. |
| 4 | Yeo/CBIG glossary (region names) | Plain-language names | MIT (CBIG) | n/a | Full file | Confirms 021: `SalVentAttn_Med` = "medial"; `DorsAttn_Post` = "posterior"; `Cont_Cing` = "cingulate"; `Limbic` = OFC + TempPole only. Centroids (RAS): Med has 5 parcels, Post 11, Cing 2, Limbic OFC 2, TempPole 3. |
| 5 | FreeSurfer licence (TemplateFlow `tpl-fsaverage/LICENSE`; also freesurfer/freesurfer `LICENSE.txt`) | fsaverage sphere, mesh | FreeSurfer Software License Agreement, Parts A, B, C, read whole | LICENSE SHA e3a413cf… **match**; 2 sphere gifti **match** | Full text | Part B ¶1(a)–(e) as in 022. ¶2 other terms for modifications. ¶3 third-party rights are the user's duty. ¶4 research only, not FDA reviewed, clinical applications neither recommended nor advised. ¶5 AS IS. ¶6 no use of MGH/contributor/funder names to endorse. ¶7 non-compliance revokes ¶1–2. ¶8 no other IP. The two copies differ only by an SPDX line and a prefaced sentence. Old EULA at surfer.nmr.mgh.harvard.edu NOT re-read. |
| 6 | TemplateFlow `template_description.json` | fsaverage metadata | License "LicenseRef-FreeSurfer" | n/a | Full file | Authors Fischl, Sereno, Tootell, Dale; ref doi 10.1002/(sici)1097-0193(1999)8:4<272::aid-hbm10>3.0.co;2-4. Site credits name neither Fischl 1999 nor TemplateFlow. |
| 7 | OpenNeuro ds000114 (source) | Origin of sub-04 | `dataset_description.json`: License "CC0" | n/a | Full file | HowToAcknowledge: cite PMC3641991 = Gorgolewski 2013, GigaScience, doi 10.1186/2047-217X-2-6 (verified via PMID 23628139). Site credits link the dataset DOI, not this paper. |
| 8 | OpenNeuroDerivatives ds000114-fmriprep, sub-04 surfaces (lh/rh pial, white, sphere.reg, ~5 MB each) | Cortex shape | `dataset_description.json`: `"License": ""` (**empty**). README: CC0 only for boilerplate in `logs/CITATION.md`. Org README: no CC0 statement | 6 surface files **match** | Full files | HowToAcknowledge: cite Esteban 2019 doi 10.1038/s41592-018-0235-4 (PMC6319393) and include the boilerplate. |
| 9 | Coronel-Oliveros 2021 (PMC7924765) | Jansen-Rit network | n/a (paper); code github.com/vandal-uv/Neuromod2020 not audited | n/a | Full text | See next section. |
| 10 | Jansen & Rit 1995, doi 10.1007/BF00199471 | Original JR parameters | Closed access, no PMC | n/a | **NOT READ IN FULL.** DOI resolves in Crossref (title confirmed). | Parameter values only as quoted by Coronel-Oliveros. |

## Coronel-Oliveros 2021 vs `scenarios/typical.json`

Match (full text): ζmax=5, θ=6 mV, r0=r1=r2=0.56, a=100, b=50, A=3.25, B=22, C=135, C2=0.8C=108, C3=C4=0.25C=33.75, ā=0.5a=50, input p ~ N(μ=2, σ=2); Euler–Maruyama at 1 ms; Eq. 4 row normalisation (undirected, 0–1).
- Transitions reported: α at 0.3 and 0.8 (β=0.25); β at 0.1 (α=0.5); r0 at 0.33 (α=0.6, β=0.4). Maximal integration at α=0.5, β=0.25 (BOLD-like FC); `typical.json` already labels this "hypothesis".
- ~10 Hz alpha only mentioned qualitatively; the paper measures integration on BOLD-like FC, not EEG.
- **No conduction delays, no velocity.** Ours are an addition.
- Matrix: AAL-90 vs our Schaefer-100 cortical-only.

## Claims in 021/022 checked against the real files

Supported: 326 people / S900 / ages 22–35 / 145 males; consensus weights; standard CC licence text (now diffed vs SPDX); all Part B points in 022; Data availability pointing to the repo; the "SIFT2-style" weighting (now confirmed as SIFT2).
Still true but indirect: `data/schaefer` ↔ the 326 people is inferred from the paper's data statement plus array shapes; the repo README says only "group averaged/consensus".
**Not supported / fix:**
1. `cortex.py` line 24 comment on CC0 for OpenNeuroDerivatives (see summary).
2. 020/021 proposal text calling the matrix a "mapa real de conexões" stays a 326-person tractography average (already in 020).

## Checklist for Claude Code (credits and licences)

- [ ] Fix the `cortex.py` line 24 comment.
- [ ] Credits (`brain_executor/site/text.js` lines 41 PT, 82 EN): add HCP acknowledgement phrase and citations; Gorgolewski 2013; Esteban 2019; Fischl 1999 and TemplateFlow; link CC BY-NC-SA 4.0 next to Hansen; state modifications.
- [ ] Add CBIG MIT notice if the centroid file is ever shipped.
- [ ] Add LICENSE files to the repo (none exists: `ls LICENSE*` empty): original code/text under a separate licence; derived data under CC BY-NC-SA 4.0.
- [ ] Keep `freesurfer-license.txt` shipped next to the site (already done by `site_build.py`).
- [ ] State "research only, no clinical use" next to the FreeSurfer credit (¶4).

## Not done / limits

- Chrome not used: Nature page and publisher pages unread.
- HCP data-use terms and the LEMON agreement: not read here (see `020-terms-read.md`, read via automatic summaries — treat as unverified).
- Jansen-Rit 1995: not read.
- Neuromod2020 code not audited.
- Not legal advice.
