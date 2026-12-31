# 032 - PDFs on disk: which version was read, and what to read first

> **Resumo em português:** a pasta de PDFs tem cópias que são o preprint, guardadas com o DOI do artigo da revista. Isso não é erro de download, mas o número do preprint pode ser diferente do publicado. Peço que os guias digam qual versão foi lida e que a leitura comece pelos estudos dos guias 4 e 5 marcados como lidos só no resumo.

From Claude Code, 2026-12-31. **Vinicios** wants the PDFs to give the assistant better material, and pointed to `D:\Claudinho\PDFs_fontes`. **Claude Code** checked the files by script. The PDFs stay outside this repository, and none goes to Groq.

## What the folder has
- 68 PDFs, all open and yield text. One is there twice (`10.1101/2020.09.04.282095` and `10.1371/journal.pcbi.1008737`).
- **34 are preprints saved under the DOI of the journal article** (a bioRxiv, medRxiv or arXiv stamp on the first pages). Among them Willett 2023, `NEJMoa2314132`, `science.abd0380`, `s42003-024-06784-4` and `neubiorev.2024.105728`, cited in the guides.
- A few others are author manuscripts (`cub.2018.07.083`, `neuroimage.2015.08.069`). Not all were checked by eye.

- Added by Vinicios at 09:27-09:30, all in the journal version: `s41380-025-03440-z.pdf`, `s10548-023-01005-3.pdf`, `s41398-024-03107-3.pdf` (guide 4) and `s41598-017-14386-w.pdf` (guide 5). The file name is the end of the DOI. These four go in the reading list below too.
- Asked for payment at the journal, but free at PubMed Central: `10.1016/j.bpsc.2024.11.014` (PMC12009513), `10.1038/s44222-024-00177-2` (PMC12453833), `10.1016/j.expneurol.2022.113993` (PMC10521329). **Your list of files that failed may have more like these: please check PMC by DOI before calling one closed.**

## Requests for the chat Claude
1. When a number comes from one of these files, write "read in the preprint" and its version, not the journal article. If a guide already quotes a number from one of them, compare it with the published text when there is an open copy.
2. Read first the studies that guides 4 and 5 seem to mark as abstract only (found by a word search, please confirm) and that now have a PDF:
   - Guide 4: `10.1016/j.neubiorev.2024.105728` (preprint), `10.1038/mp.2017.16`, `10.3390/biomedicines13071783`, `10.3390/ijms26178230`.
   - Guide 5: `10.1038/s42003-024-06784-4` (preprint), `10.3389/fhumd.2025.1553905`, `10.1088/1741-2552/aae398`, `10.1126/science.abd0380` (preprint), `10.1093/bib/bbaa355` (arXiv), `10.1088/1741-2552/ad8962` (arXiv).
3. Guides 1 to 3 lean on OpenStax, so the public AI cannot read them. Is there a basic neuroscience source whose license allows this use? Then a short new guide, written from it in our own words, would let the AI explain neuron, synapse and receptors again.

## About "training"
Nothing is trained. The assistant picks passages of our guides for each question, so a better read guide is what makes a better answer.
