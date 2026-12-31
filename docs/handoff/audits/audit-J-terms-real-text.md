# Audit J — Terms and licences, read from real page text (2026-12-31)

## Resumo (PT-BR)

Li, no texto real das páginas (via navegador Edge do Vinicios, `get_page_text` / texto do DOM), os termos do HCP, a página do LEMON no INDI/NITRC, o artigo do LEMON (PMC6371893), a pasta GWDG e o fim do artigo de Hansen 2022 (PMC9630096). Não é aconselhamento jurídico.

- **HCP (Open Access Data Use Terms, 26/04/2013):** são 9 itens (não 6). Os mais importantes: não tentar identificar nem contatar participantes; cumprir as regras da instituição (pode exigir IRB/Comitê de Ética; os dados "não são considerados anonimizados"); redistribuir dados originais ou derivados só sob os mesmos termos; incluir a frase de agradecimento literal (abaixo) e citar as publicações do HCP; não incluir o consórcio como autor só por usar os dados. Quem usa os dados precisa ter se registrado e aceitado os termos no ConnectomeDB. **Isto é uma decisão humana do Vinicios** (a Claude não aceita termos por ele). O projeto, até agora, usa só mapas derivados do Hansen, e não dados brutos do HCP.
- **LEMON (INDI):** a página diz apenas "Data Sharing License: PDDL". Não achei, no texto real, nenhum acordo de uso de dados a assinar para o EEG, nem texto sobre "termos de uso" no artigo (a frase do resumo anterior sobre "usuários concordam com termos de uso" **não foi confirmada** no texto real; tratar como não confirmada). O artigo (Scientific Data 2019) está sob CC BY 4.0. A política INDI diz que os sujeitos são rotulados com IDs INDI, e o arquivo de correspondência com os IDs originais existe, mas o projeto **não o baixa** (decisão já tomada). O consentimento dos participantes inclui "compartilhamento anônimo" dos dados. As idades vêm em faixas de 5 anos.
- **GWDG:** o índice não tem README nem arquivo de licença na raiz nem na pasta EEG (só `EEG_Info` e as pastas Localizer/Preprocessed/Raw).
- **Hansen 2022:** artigo CC BY 4.0. Dados e código em `github.com/netneurolab/hansen_receptors` (esse repositório é CC BY-NC-SA 4.0, já auditado). Atlas Schaefer-100 vem do netneurotools. HCP e ENIGMA têm seus próprios acessos.

## Body (English)

Method: real page text read through the user's Edge browser. No captcha appeared. Nothing was downloaded or signed. Not legal advice.

### 1. HCP WU-Minn Open Access Data Use Terms (release Apr 26, 2013)

Source: https://www.humanconnectome.org/study/hcp-young-adult/document/wu-minn-hcp-consortium-open-access-data-use-terms (PDF: https://www.humanconnectome.org/storage/app/media/data_use_terms/DataUseTerms-HCP-Open-Access-26Apr2013.pdf, not opened). The parent page ("Data Use Terms") says Open Access data needs a free ConnectomeDB account plus agreement to the terms, that everyone working with the data (including through shared copies) must agree, and that the data "are not considered de-identified".

The terms, paraphrased in order (9 items):
1. No attempt to establish identity of, or contact, any subject.
2. No code linking to Protected Health Information, and no extra individual information, will be given.
3. Comply with institutional rules; IRB/Ethics review may be needed; certificate available on request.
4. May redistribute original and derived data only under these same Data Use Terms.
5. Acknowledge HCP data when publicly presenting results or algorithms that used them.
6. Required acknowledgement wording (literal, quoted from the page):
   > "Data were provided [in part] by the Human Connectome Project, WU-Minn Consortium (Principal Investigators: David Van Essen and Kamil Ugurbil; 1U54MH091657) funded by the 16 NIH Institutes and Centers that support the NIH Blueprint for Neuroscience Research; and by the McDonnell Center for Systems Neuroscience at Washington University."
7. Cite relevant HCP methods publications (list: http://www.humanconnectome.org/about/acknowledgehcp.html).
8. Do not list the WU-Minn HCP Consortium as author based only on data use.
9. Violation ends access privileges.

Restricted data (family structure, exact age, handedness) needs a separate application (terms updated Feb 11, 2022); the project uses none.

Open point for the human: the project's repo only ships Hansen-derived maps, not HCP raw or processed data. Whether the HCP terms bind a derived-only repo is for the user (and, if needed, an ethics office) to decide. Safe default: keep the acknowledgement and the "same terms" notice next to any HCP-derived file.

### 2. LEMON

- INDI/NITRC page (https://fcon_1000.projects.nitrc.org/indi/retro/MPI_LEMON.html): "Data Sharing License: PDDL". Page header counts N=228 (young 154, old 74); the paper abstract says 227 (young 153). Data in S3 `fcp-indi/data/Projects/INDI/MPI-LEMON`. No data-use agreement or terms text on the page. It says that subjects carry INDI IDs and a CSV maps them to the original IDs. Do not use that CSV.
- Paper (https://pmc.ncbi.nlm.nih.gov/articles/PMC6371893/, Babayan et al. 2019, Sci Data 6:180308, doi 10.1038/sdata.2018.308): licensed CC BY 4.0 (credit, link to licence, indicate changes). Participants gave written consent "including agreement to their data being shared anonymously". Ethics: Leipzig medical faculty, ref. 154/13-ff. Usage Notes read in full: they describe formats and locations (GWDG, INDI, OpenNeuro, NITRC), say preprocessed EEG exists for N=203 in EC and EO, and say ages were binned in 5 years "for the purpose of anonymity". **They contain no terms-of-use clause.** The string search for "terms of data use", "data use" and "CC0" in the page returned nothing. The CC0-for-metadata claim stays unconfirmed from this page.
- GWDG (https://ftp.gwdg.de/pub/misc/MPI-Leipzig_Mind-Brain-Body-LEMON/): directory index only; EEG folder holds `EEG_Info`, `EEG_Localizer_BIDS_ID/`, `EEG_Preprocessed_BIDS_ID/`, `EEG_Raw_BIDS_ID/`. No README or LICENSE file found.
- Conclusion: for EEG there is no signed agreement; the stated licence is PDDL (data) and CC BY 4.0 (paper). Be conservative anyway: cite the paper, never try to identify people, keep group-level outputs only, do not publish per-subject rows.

### 3. Hansen 2022 (https://pmc.ncbi.nlm.nih.gov/articles/PMC9630096/)

Paper: Nature Neuroscience, © The Author(s) 2022, CC BY 4.0. End of page read (funding, contributions, peer review, data and code availability, competing interests). Data availability: all analysis data at github.com/netneurolab/hansen_receptors; PET maps in neuromaps; HCP at db.humanconnectome.org; Neurosynth; ENIGMA toolbox; Schaefer-100 and Desikan–Killiany from netneurotools. Code at the same repo. The repo licence (CC BY-NC-SA 4.0) was audited earlier, see 021-answer.

## Checklist for Code (credits and licence lines)

- [ ] HCP: add the literal acknowledgement sentence (section 1, item 6) to README and demo credits wherever HCP-derived results appear; cite the HCP method papers; state that derived data are shared under the HCP Open Access terms.
- [ ] HCP: no attempt to identify or contact participants; do not name the consortium as author.
- [ ] Hansen 2022: cite the paper (CC BY 4.0) and link the repo with "CC BY-NC-SA 4.0" beside it; say what was modified; derived data keep CC BY-NC-SA 4.0.
- [ ] LEMON: cite Babayan et al. 2019 (doi 10.1038/sdata.2018.308), write "CC BY 4.0" for the paper and "PDDL" for the data as stated by INDI; add the sentence "Data used without any attempt to identify participants".
- [ ] LEMON: do not use `name_match.csv`; do not publish per-subject rows; report group medians and IQR only.
- [ ] Demo and README must not say "CC0 metadata" for LEMON (unconfirmed).
- [ ] Keep "not legal advice" and "not medical advice" lines.
- [ ] The decision to accept the HCP terms is the user's; Claude did not sign or register anything.
