# Audit D — notebook lines 194-257 (design decisions, Rounds 5 and 6 part 1)

Date: 2026-12-31. Auditor: fork D. No notebook/guide/code edits made. Not legal or medical advice.
Method: real full text via PubMed full-text tool (dumped to /tmp/auditD, checked by regex) where PMCID exists; PubMed/OpenAlex abstract otherwise. WebFetch not used as evidence.

## Resumo (PT-BR)

**O que se sustenta:** Thomson, Kubota, Steel, Rideaux (agora resolvido), Lin, Dekker, Belbin, Du, Vidal, Marzano, Lehue, Coronel-Oliveros, Hansen, Chakravarty, Menopause review, Sublette (resumo).

**O que deve mudar:**
1. **Ashok 2017 (L211):** Chang (aumento de DAT) estudou pacientes **eutímicos**, não deprimidos; Anand (diminuição) estudou grupo **misto** (6 deprimidos + 5 eutímicos). O D2/3 elevado é sobretudo de mania **psicótica**. A própria revisão é inconsistente (resumo fala em DAT aumentado na depressão bipolar).
2. **Tseng 2024 (L212):** o notebook põe p = 0,002 na razão Glx/GABA; o real é **p = 0,023** para a razão; p = 0,002 é só do Glx.
3. **Livezey (L253):** título/ano errados: "Deep learning approaches for neural decoding across architectures and recording modalities", Brief Bioinform 2021 (online 2020), Livezey & Glaser. Os "limites declarados" vieram do resumo do arXiv e **não estão** no resumo do PubMed; texto NÃO lido.
4. **Pun 2024 (L255):** há texto aberto (PMC11494208); li o texto, não só o resumo. Atualizar o rótulo.
5. **Munn 2021 (L245):** agora lido no texto: 59 participantes saudáveis em 7 T + 14 meditadores (Hasenkamp 2012). O "ganho" é hipótese testada por fMRI, indireta.
6. **Guetschel, Lavazza, Drew:** texto NÃO lido (Chrome não aprovado nesta sessão).
7. Lin/Dekker/Belbin: rótulo de leitura pode passar a "texto integral".

## Per-source table

| # | Source (DOI) | Notebook claim (line) | Real text says | Verdict | Depth | Suggested sentence |
|---|---|---|---|---|---|---|
| 1 | Ashok 2017, [10.1038/mp.2017.16](https://doi.org/10.1038/mp.2017.16) (PMC5401767) | L211: DAT conflicting in bipolar depression, Chang up vs Anand down; Yatham no D2 difference in non-psychotic mania | Yatham: n=13/14, valproate, [11C]raclopride, no striatal D2 difference (matches). Elevated D2/3 mainly in *psychotic* mania (N-[11C]methylspiperone, also binds 5HT2). Chang: DAT up in drug-naive **euthymic** (n=17, TRODAT-1). Anand: down in mixed 6 depressed + 5 euthymic ([11C]CFT). Only depression-only increase: Amsterdam & Newberg (n=5). Review text/abstract partly inconsistent | PARTLY / mismatch on attribution | Full text | "Os achados de DAT são conflitantes: aumento em eutímicos (Chang), redução em grupo misto eutímico/deprimido (Anand); o D2/3 elevado aparece sobretudo em mania psicótica, e em mania sem psicose (Yatham) não houve diferença." |
| 2 | Tseng 2024, [10.1017/S0033291724001326](https://doi.org/10.1017/S0033291724001326) (PMID 38825858; closed) | L212: 34 euBD, 55 HC; Glx/GABA higher PCC (p=0.002); Glx p=0.002 | Abstract: ratio higher p=0.023, driven by Glx p=0.002; attention worse p=0.001 | PARTLY (ratio p wrong) | Abstract only | "razão Glx/GABA maior no cingulado posterior (p = 0,023), puxada por Glx mais alto (p = 0,002)." |
| 3 | Du 2023, [10.1038/s41380-023-02079-y](https://doi.org/10.1038/s41380-023-02079-y) (PMID 37117459) | L216 | 54 studies, N=1501; NAA and GABA lower frontal, Glu higher PFC; age associated only with GM NAA and WM Glx | Matches | Abstract only | add "idade só para NAA (substância cinzenta) e Glx (branca)" |
| 4 | Thomson 2024, [10.1016/j.neubiorev.2024.105728](https://doi.org/10.1016/j.neubiorev.2024.105728) (PMC11602446) | L217 | Lower GABA, NAA; most in children, limbic | Matches | Full text | — |
| 5 | Kubota 2025, [10.1038/s41380-025-03440-z](https://doi.org/10.1038/s41380-025-03440-z) (PMC13190299) | L218 | 33 ASD vs 52 controls, 7 T; Gln thalamus p=0.008 (n 26/44), rTPJ p=0.006 (30/49); ACC p=0.04 not surviving Bonferroni; Glu, GABA no effect; Gln/Glu p=0.016 | Matches | Full text | add per-region n smaller than 33/52 |
| 6 | Steel 2020, [10.1016/j.neuroimage.2020.117112](https://doi.org/10.1016/j.neuroimage.2020.117112) (PMC9652611) | L223 | n=220, 19 sites, R=0.52; controlling NAA and creatine reduces it ("suggesting" regional metabolism) | Matches | Full text | soften "então parte reflete" to "sugere" |
| 7 | Rideaux 2022, [10.1016/j.neuroimage.2022.119273](https://doi.org/10.1016/j.neuroimage.2022.119273) (PMC9924060) | L224: occipital Glx unchecked | 193 adults 7 T. Common GABA+/Glx ratio in **occipital, not prefrontal** (prefrontal replicated 3 T n=78); GABA+/Glu common in both | Matches; gap closed | Full text | "razão comum GABA+/Glx no occipital, não no pré-frontal." Static-ratio caveat is the notebook's own |
| 8 | Lin 2016, [10.1016/j.nicl.2016.06.001](https://doi.org/10.1016/j.nicl.2016.06.001) (PMC4908308) | L230 | 22 DS, 15 controls, PCC; NAA, Glx lower in DS with dementia; mI higher in all DS | Matches | Full text | label → texto integral |
| 9 | Dekker 2017, [10.1016/j.dadm.2017.11.001](https://doi.org/10.1016/j.dadm.2017.11.001) (PMC5956808) | L231 | DS 4, DS+AD 17, EOAD 11, controls 10; MHPG lower in DS. Age confound: median death age DS 39.5 y vs 65.5 y; some regions n=2 | Matches (+context) | Full text | add age confound |
| 10 | Belbin 2020, [10.1186/s13024-020-00398-0](https://doi.org/10.1186/s13024-020-00398-0) (PMC7433053) | L232 | CSF NPTX2 lower: aDS 0.6x (n=49), pDS 0.5x (18), dDS 0.3x (27), adj.p<0.0001; controls 34; marker of inhibitory-circuit function, linked to GluA4 | Matches | Full text | note it is a protein marker, not MRS/receptor |
| 11 | Menopause and Mental Health, [10.1007/s12325-025-03427-w](https://doi.org/10.1007/s12325-025-03427-w) (PMC12858536) | L236 | Oestradiol modulates serotonin; progesterone→allopregnanolone acting at GABA receptor; narrative review (Adv Ther 2026) | Matches | Full text | — |
| 12 | Sublette 2026, [10.1016/j.jpsychires.2026.05.028](https://doi.org/10.1016/j.jpsychires.2026.05.028) (PMID 42173043) | L240 | n=21/63/27; higher BP_F tied to mood disorder, not BPD (F=3.64, p=0.03); no effect of impulsivity, aggression, severity, suicidality | Matches | Abstract only (full text empty) | — |
| 13 | Lehue 2025, [10.1371/journal.pcbi.1012852](https://doi.org/10.1371/journal.pcbi.1012852) (PMC12585100) | L244 | Wilson-Cowan, empirical connectome + receptivity map; ACh→coupling, NA→input-output slope; 71 participants (data from ref 9) | Matches on the version fetched; newer version (4 Nov 2025) not compared | Full text | keep version warning |
| 14 | Munn 2021, [10.1038/s41467-021-26268-x](https://doi.org/10.1038/s41467-021-26268-x) (PMC8516926) | L245 | Hypothesis (neural gain) tested with 59 healthy 7 T participants + 14 meditators (Hasenkamp 2012, 3 T); LC/BF fMRI time-locked to energy landscape | Matches | Full text (now) | "testa a hipótese de que o sistema de arousal modula o ganho; evidência por fMRI, indireta." |
| 15 | Vidal 2017, [10.1016/j.nucmedbio.2017.07.008](https://doi.org/10.1016/j.nucmedbio.2017.07.008) (PMID 28917111) | L249 | [11C]PF-3274167 rat: no specific OTR binding, P-gp substrate, not suitable | Matches | Abstract only | — |
| 16 | Marzano 2017, [10.1002/jlcr.3535](https://doi.org/10.1002/jlcr.3535) (PMID 28670707) | L249 | Three GSK antagonists in pig, not suitable | Matches | Abstract only | — |
| 17 | Livezey, [10.1093/bib/bbaa355](https://doi.org/10.1093/bib/bbaa355) (PMID 33372958) | L253 "Livezey 2020" | Title/year differ (see summary). Abstract: architectures, spikes to fMRI. Limits (data, interpretability, drift, cost) NOT in abstract | Mismatch (year/title); limits unverified | Abstract only; arXiv not read | cite as Livezey & Glaser 2021; mark limits "NOT READ IN FULL" |
| 18 | Guetschel 2024, [10.1088/1741-2552/ad8962](https://doi.org/10.1088/1741-2552/ad8962) (OpenAlex W4403589765; arXiv 2405.19345) | L254 | Abstract: 81 articles, **31** autoencoders, 13 SSL, no standard foundation models, transfer learning main motivation. "34" in method NOT verified | Partly (abstract matches; 34 unverified) | Abstract only. NOT READ IN FULL (Chrome not approved) | keep caution |
| 19 | Pun 2024, [10.1038/s42003-024-06784-4](https://doi.org/10.1038/s42003-024-06784-4) (PMC11494208) | L255 | Two BrainGate2 participants (142 and 28 days); model drift = changes in the neural-signal/intent relationship; MINDFUL measures instability without labels | Matches | Full text | "dois participantes BrainGate2" |
| 20 | Lavazza 2025, [10.3389/fhumd.2025.1553905](https://doi.org/10.3389/fhumd.2025.1553905); Drew 2024, [10.1038/d41586-024-00304-4](https://doi.org/10.1038/d41586-024-00304-4) | L256 | NOT READ IN FULL / not re-checked; DOI resolution not verified | Not checked | None | — |
| 21 | Chakravarty 2025, [10.1038/s42003-025-09315-x](https://doi.org/10.1038/s42003-025-09315-x) (PMC12795805) | L197 | Simulations: spectral slope cannot predict E/I conductance ratio; only a small set consistent | Matches decision 3 (modelling, not human data) | Full text | — |
| 22 | Coronel-Oliveros 2021, [10.1371/journal.pcbi.1008737](https://doi.org/10.1371/journal.pcbi.1008737) (PMC7924765) | L198 decision 1 | Jansen-Rit, AAL 90 regions; excitatory gain α and inhibitory gain β (ACh), filter gain = sigmoid slope (NA). No receptor atlas | Matches for gains; receptor-density mapping is the notebook's own proposal | Full text (key passages) | say "design inspired by" |
| 23 | Hansen 2022, [10.1038/s41593-022-01186-3](https://doi.org/10.1038/s41593-022-01186-3) (PMC9630096) | L198 | 19 receptors/transporters, 9 systems, >1,200 healthy, 100 cortical regions | Matches (light check; licence audited by H) | Passages | — |

## Flags
- Summary-level numbers absent from real text: Tseng ratio p (0.002); Livezey limits; Guetschel "34".
- No retractions found for sources read.
- Not done: arXiv Livezey, Guetschel full text, Lavazza/Drew; needs Chrome approval or a retry.
