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

## Detailed reading (2026-12-31): label files, centroids and the Hansen LICENSE
Read from the files themselves this time, not from page summaries: the Schaefer 2018 100-parcel 7-network label list and its centroid table (MNI RAS, CBIG repository, master branch) and the Hansen repository LICENSE.md (standard CC BY-NC-SA 4.0 legal text, as fetched).

**1. Region names, resolved with the real labels and centroids**
- **`Med`** appears only as `SalVentAttn_Med` (3 parcels in the left hemisphere, 2 in the right). Centroids are near the midline (x -11 to 11), y +20 to -34, z 34 to 62: medial frontal and cingulate/paracentral territory. "Parte medial" is correct; "medial, na rede de saliência" would be more exact.
- **`Post`** appears only as `DorsAttn_Post` (6 left, 5 right). Centroids run from y -25 to -68, z -13 to 66, spread over posterior parietal and occipito-temporal-parietal territory, one near the post-central region (-57, -25, 39). So "parte posterior" holds, but "parietal posterior" is closer to where the parcels lie. In this scheme the README's `PostC` (post central) is a different abbreviation; the one in use here is plain `Post`.
- **`Cing`** appears only as `Cont_Cing` (one parcel per hemisphere), centroid (-4, -26, 33) and (5, -27, 33): the middle-to-posterior cingulate. "Cíngulo" is fine; saying "cíngulo, parte média/posterior" is more exact.
- **`Par`** appears in `Cont_Par` (left 1, right 2) and `Default_Par` (left 2, right 1): parietal, fine. **`FrOperIns`**: inside the salience network, near the anterior insula and frontal operculum (-41, -1, -7; 40, 8, 1): fine.
- **`Limbic`** contains only `OFC` and `TempPole` parcels in the 100-parcel version (orbitofrontal and temporal pole; centroids z -20 to -38). It does not include amygdala, hippocampus or cingulate. My earlier suggestion stands: do not let the page imply emotion; say "a rede que o atlas chama de límbica (orbitofrontal e polo temporal)".
- Still not read: a source that defines the seven network names; keep them marked as from the Yeo 7-network scheme by general knowledge.
- Centroids are a point per parcel, not the whole region. They confirm location, not extent.

**2. Hansen license**: LICENSE.md is the standard CC BY-NC-SA 4.0 text, with no extra terms for derived results. The earlier reading (credit and a note of changes, non-commercial, same license on the derived file) stands. Share-alike applies to the adaptation of the data (for example the top-5 lists); I did not find that the repository separates data and code licenses, so keep the connection data apart from the code.

**3. Group map**: unchanged from the first answer; the deeper reading of the paper's Methods covered only the first half of the page (100,000 of 202,067 characters). The statement "HCP S900, 326 unrelated people, 100 Schaefer regions, consensus network" stands per the paper; the link to the repository file is still unverified.

## Confirmation (2026-12-31): is `data/schaefer` the 326-person network?
Checked in the repository itself (sparse clone of `netneurolab/hansen_receptors`, folder `data/schaefer`) and with a cell run on the files.
- The folder holds `sc_weighted.npy`, `sc_binary.npy` and `fc_weighted.npy`, each 100 x 100.
- `sc_weighted`: symmetric, zero diagonal, values from 0 to 1 (the lowest non-zero is 0.107), 22.7% of pairs non-zero (mean of the non-zero weights 0.554). `sc_binary` has the same 22.7% density and is zero exactly where the weights are zero.
- This matches the paper's description (a binary consensus network, with edge weights as log streamline counts averaged over people and scaled 0 to 1) and the 100-region Schaefer size.
- **Not shown by the files:** which people they came from. The repository README says only "group averaged/consensus"; the paper says HCP S900, 326 unrelated people (first half of Methods) and that all data are in this repository (data availability statement). So the match is by shape and by the paper's own statement, not by a file note. Wording stays "segundo o artigo".
- Second half of the paper page (up to character 200,000 of 202,067): no tractography limitations stated there; the Methods (before character 100,000) were read in the first pass. Not read: the last 2,067 characters.
- The top-5 per node range up to about 0.85 to 0.88 in weight (two nodes checked); they are weights of a group map with no direction.

## Correction (2026-12-31): Hansen LICENSE.md now read in full
An automatic review noted that the earlier sentence "plain CC BY-NC-SA 4.0 with no extra terms" rested on the first 8 lines. I then read the whole file (437 lines). It is the Creative Commons BY-NC-SA 4.0 legal code from preamble to closing notice. Searches for any added text (names, "additional terms", exceptions) found none. I could **not** diff it against the official text on the Creative Commons site (the fetch was refused), so "unmodified" is my reading, not a byte comparison.
Points read that matter for the site: Section 3(a) (credit, copyright notice, a notice that refers to the license, a link to the material, **an indication that it was modified**, and a link to the license text); Section 3(b) ShareAlike (adapted material shared under the same license or a BY-NC-SA compatible one, no extra terms or technical measures that restrict those rights); Section 4 (sui generis database rights: extracting and sharing a substantial part of a database is allowed for NonCommercial purposes only); NonCommercial means not primarily intended for commercial advantage or monetary compensation (Section 1(k)). The top-5 lists are a small extract of the connection matrix; whether that is "a substantial portion of a database" is a legal question I did not settle.

## Decision (2026-12-31, Vinicios): use the Hansen map openly
Vinicios said the project is open and agrees to use all of it, and that it may become the project's own material later. Practical meaning, for Code:
- Use the Hansen 2022 group map (and any other CC BY-NC-SA data) in the demo and in derived files, under these conditions: credit (authors, paper, repo link, license link), a clear note that the data was modified/summarised, and **the derived data released under CC BY-NC-SA 4.0** (or a compatible license), with no extra restrictions.
- Keep the project's **own original code and text** separate from the derived data, each with its own license file. Original parts can carry any license the owners choose; the derived Hansen parts stay BY-NC-SA.
- "Becoming our own material" holds for what we create ourselves. It does not remove the NonCommercial and ShareAlike terms from the Hansen-derived parts: commercial use of those would need permission from the rights holders. Not legal advice.
- FreeSurfer Part B text and the prefaced sentence still ship with the fsaverage-derived mesh (see 022-answer).
