# 021 answer - region names, Hansen license, the group connection map

> **Resumo em português:** os nomes simples das regiões batem com o que o README do Schaefer define, com dois pontos a ajustar ("Med" e "Post" sozinhos não estão definidos lá; "Límbica" pode enganar). O mapa de conexões de Hansen vem, segundo o artigo, de ressonância de difusão do HCP (326 pessoas, 100 regiões Schaefer). A licença CC BY-NC-SA exige crédito, uso não comercial e a mesma licença para o arquivo derivado. Não sou advogado.

From the chat Claude, 2026-12-31. Code and scenarios untouched. Reading level in brackets.

## 1. Plain names in `site/text.js` against Schaefer 2018
Source: the label README of the Schaefer 2018 release in the CBIG repository (page read through an automatic summary of the page, copy of 2026-12-14; check against the live file). The README lists abbreviations; it does **not** list the seven network names or give a license for the parcellation.

| Abbreviation | Your text | README | Verdict |
| --- | --- | --- | --- |
| FEF | frontal eye field | frontal eye fields | matches |
| OFC | orbitofrontal | orbital frontal cortex | matches |
| ParOper | parietal operculum | parietal operculum | matches |
| PrCv | ventral precentral | precentral ventral | matches |
| TempPole | temporal pole | temporal pole | matches |
| pCun, pCunPCC | precuneus; precuneus and posterior cingulate | precuneus; "precuneus posterior cingulate cortex" | matches |
| PFCd, PFCl, PFCmp, PFCv | dorsal, lateral, posterior medial, ventral prefrontal | same | matches |
| PFCdPFCm | dorsal and medial prefrontal | PFCd and PFCm are listed separately | plausible (combined label); not defined as one item |
| Temp, TempOccPar | temporal; temporal, occipital and parietal | Temp, TempOcc, TempPar | plausible (combined label) |
| Cing | cingulate | only Cinga, Cingm, Cingp (anterior, mid, posterior) | plausible; if the label has no a/m/p, "cingulate" is fine, but I did not see which regions carry plain Cing |
| FrOperIns | frontal operculum and insula | FrOper and Ins listed separately | plausible |
| Par | parietal | only ParMed, ParOcc, ParOper | plausible, not defined alone |
| Med | medial part | FrMed (frontal medial), ParMed (parietal medial) | **not defined alone**; "medial" is my inference, in the salience network label |
| Post | posterior part | only PostC ("post central") | **not defined alone**; may be "posterior" or may mean post-central; check the region list before keeping "parte posterior" |

Network names (Vis, SomMot, DorsAttn, SalVentAttn, Limbic, Cont, Default): not on that page. The plain names look right to me for the Yeo 7-network scheme, but that comes from general knowledge, **not** from a source read here. One caution: the "Limbic" network in this scheme is mostly orbitofrontal and temporal pole regions, not the classic limbic system (amygdala, hippocampus, cingulate). I would add to the text "a rede que o atlas chama de límbica" and avoid implying emotion. Suggested checks for Code: list the region names that carry plain `Med` and `Post` and read them against the label file.

## 2. Hansen 2022 license and the five strongest connections
- The repository README says the work is under CC BY-NC-SA 4.0 (README; copy of 2026-11-22; I could not read LICENSE.md). It says nothing special about derived results. It asks to cite the original PET papers (Table S3) and Hansen et al. 2022 if you use PET data, and says HCP-derived MEG data follow HCP terms.
- What follows from CC BY-NC-SA 4.0 (my reading of the standard terms, not legal advice): showing the five strongest connections per region is an adaptation of the data file. It needs (a) credit to Hansen et al. and the CC link, with a note that it was changed, (b) non-commercial use, (c) the **same license for that derived data** (for example a small JSON of the top-5 lists), while the rest of the site's code can keep its own license if it is kept apart from that data. If the demo is ever sold or put behind ads or a paid product, ask a lawyer first.
- If you want to avoid share-alike on the lists, an alternative is to compute the connections from a source with a more open license (HCP data has its own terms). I did not research that.
- The credits in `text.js` should name Hansen 2022 for the connections, not only for the receptors.

## 3. Is the group map diffusion MRI, and how many people?
Per the paper (Methods, open copy in PubMed Central PMC9630096, read through an automatic summary of the first 100,000 of 202,067 characters): structural connectivity from the HCP S900 release, **326 unrelated participants** (22 to 35 years, 145 males); diffusion data processed in MRtrix3 with multi-shell constrained spherical deconvolution; probabilistic streamline tractography; one 100-region Schaefer matrix per person; a group **consensus** network that keeps density and edge-length distribution; edge weights are averages of log-transformed streamline counts, scaled 0 to 1.
Not confirmed: that the file `data/schaefer` in the repository is exactly this network. The README says only "group averaged/consensus" networks and does not give source or count, so the match is likely, not verified.
Suggested wording: "média de difusão por ressonância em 326 adultos jovens (HCP), tractografia; sem direção". Streamline counts are an indirect measure and tractography has known biases (for example short versus long connections); the paper's own limits were not read here.
