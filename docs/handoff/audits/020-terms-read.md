# 020 terms read - HCP open-access terms, LEMON terms, end of the Hansen paper (DRAFT)

> **Resumo em português:** li os termos do HCP (6 itens): não identificar nem contatar participantes; dados e **dados derivados** só podem ser redistribuídos sob os mesmos termos; a frase de agradecimento e as citações do HCP são obrigatórias em publicações. Isso vale para o mapa de conexões de Hansen. O LEMON não mostra um contrato próprio nas páginas que li: só a licença PDDL (INDI) e o pedido do artigo para aceitar termos de uso, que proíbem identificar pessoas (nos dados comportamentais). Não use o arquivo `name_match.csv` do INDI. O fim do artigo de Hansen não traz termos do HCP. Não é aconselhamento jurídico.

From the chat Claude's fork, 2026-12-31. Not legal advice. Nothing committed; code, notebooks and guides untouched. **Read depth for every item: automatic summary of the page (WebFetch), not the page text itself**, unless stated.

## 1. HCP WU-Minn Open Access Data Use Terms
Source: https://humanconnectome.org/study/hcp-young-adult/document/wu-minn-hcp-consortium-open-access-data-use-terms (dated 26 Apr 2013; PDF `DataUseTerms-HCP-Open-Access-26Apr2013.pdf`). Six numbered terms:
1. No attempt to establish the identity of, or contact, any included subject.
2. Code that would link the data to Protected Health Information is not given to users.
3. Institutional rules apply (IRB/ethics may be needed); the released data "are not considered de-identified".
4. Redistribution of the data **and derived data** is allowed "as long as the data are redistributed under these same Data Use Terms".
5. Papers and presentations must carry the HCP acknowledgment sentence (begins "Data were provided [in part] by the Human Connectome Project, WU-Minn Consortium"; the full sentence names principal investigators, grant and funders: copy it from the page) and cite the relevant HCP papers (annotated list: https://humanconnectome.org/study/hcp-young-adult/document/hcp-citations). The Consortium is not to be listed as an author for data use alone.
6. Breaking the terms ends access privileges.
Not addressed on the page: commercial use, family relationships (as seen in the summary).

**What this means here (my reading):** the Hansen connection map is derived from HCP S900 diffusion data. Term 4 says derived data travel under the same terms, and Hansen's README says "HCP data redistribution must follow their data terms" (registration with ConnectomeDB, agreement to terms, Open Access registration). The group map is an average of 326 people, not individual data, and Hansen published it, but whether our top-5 extract needs its own HCP agreement/notice is a question I cannot settle. Safe course: show the acknowledgment sentence and HCP citations next to the connections, say the data come under the HCP Open Access terms, and have the owners register for Open Access in ConnectomeDB if they have not.

## 2. Hansen repo README (read earlier via summary, dated 18 Oct 2026 copy)
- Licence CC BY-NC-SA 4.0.
- "If you use any of the PET data, please cite (1) the paper(s) that originally collected the data" (list in `Table_S3.xlsx`), and (2) the Nature Neuroscience paper.
- MEG folder: group-average power maps for six bands from 33 unrelated HCP subjects. We do not use them; if the demo ever does, HCP terms apply as above.
- "HCP data redistribution must follow their data terms"; "Please also cite relevant publications" per the HCP terms document.

## 3. Hansen 2022 paper, last part (PMC9630096; I read the span that reaches the end of the page)
- Data availability: analysis data in `netneurolab/hansen_receptors`; volumetric PET maps in neuromaps; HCP data at db.humanconnectome.org; Neurosynth at neurosynth.org; ENIGMA via the ENIGMA toolbox; Schaefer-100 and Desikan-Killiany parcellations from netneurotools.
- Code availability: same repository.
- Supplementary Table 3 holds methodological details for each PET tracer.
- No HCP data-use statement, no acknowledgements section in that span; the page footer states no licence for the article (an earlier read of the first span showed CC BY 4.0 for the article).

## 4. LEMON
- INDI/NITRC main page: Data Sharing License **PDDL 1.0** (https://opendatacommons.org/licenses/pddl/1.0/). No "Data Usage/Terms/Citation" section on the page. Descriptor papers listed: Babayan 2019, Sci Data 6:180308; Mendes 2017, bioRxiv 164764.
- INDI EEG download page: no terms or licence; only "Be sure to review Phenotypic Information prior to using this data". Preprocessed n = 204; sizes about 250 MB raw, 55 MB preprocessed per person.
- Paper Usage Notes: three access tiers (1 complete data at GWDG/INDI; 2 MRI raw at OpenNeuro; 3 behavioural at NITRC). Users are "kindly asked to first agree to the terms of data usage"; the behavioural terms "prohibit identifying individuals on these phenotyping data". Nothing on citation, redistribution or commercial use there. The paper does not say how the agreement is collected.
- I did not find a separate agreement text on the INDI or GWDG pages I read. Not found is not the same as absent: the GWDG tier-1 download may show one. Not read.
- **Do not use** `name_match.csv` (INDI notes it matches INDI IDs to original IDs): using it could re-identify people, which the paper's terms prohibit for behavioural data and good practice forbids for all of it. Use `Participants_LEMON.csv` (age bins, sex) only.
- Cite Babayan 2019 (doi 10.1038/sdata.2018.308) and the data DOI 10.15387/fcp_indi.mpi_lemon.

## 5. Checklist for Code: credits and licence files
- [ ] Credits page: Hansen 2022 (Nature Neuroscience) for the connections, with link to the repo and to CC BY-NC-SA 4.0; a statement that the data were modified (top-5 per region, scaled).
- [ ] HCP acknowledgment sentence (copy the full text from the HCP terms page) and the HCP citations next to the connection views; a line saying the underlying data come under the WU-Minn HCP Open Access Data Use Terms.
- [ ] Owners: confirm Open Access registration in ConnectomeDB (human step; not done by me).
- [ ] PET papers from Hansen Table S3 for any receptor map shown.
- [ ] Schaefer 2018 parcellation credit; FreeSurfer Part B text with the prefaced sentence (see 022-answer); OpenNeuro ds000114 (CC0) for the folds.
- [ ] LEMON (only if shown or used for numbers): Babayan 2019 + data DOI, PDDL note, "measured on open data, not a norm"; no `name_match.csv`; no per-person identifiers in outputs.
- [ ] Two licence files in the repo: original code/text (owners' choice) and derived data (CC BY-NC-SA 4.0 plus the HCP notice).
- [ ] Re-check the terms pages before publishing: they may change, and I read summaries only.
