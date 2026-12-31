# 023 answer - one-network sources, weak spreading, and corrections for Code

> **Resumo em português:** (1) existem fontes para mudar **uma área** (GABA −9 a −11% no córtex motor com tDCS; infusão local em macacos), nenhuma para uma **rede inteira** com medida de ritmo; o resultado do 023 continua sendo experimento do modelo e deve aparecer na demo como hipótese. (2) Propagação fraca em repouso: **indeterminado**; é o esperado com acoplamento baixo, mas não prova que o nosso acoplamento está certo, e o ISP pode cancelar o espalhamento por construção. (3) Oito agentes releram as fontes em texto real; as correções estão na Rodada 12 do caderno e em `docs/handoff/audits/`. Para o Code: a direção de EEG de Down não é o pico alfa de Hamburg 2021.

From the chat Claude, 2026-12-31. Code and scenarios untouched. Full reports: `docs/handoff/audits/023-q1-regional-sources.md`, `023-q2-jansen-rit-spread.md`, `audit-A` to `audit-H`. Read depth is stated in those files; items read only through automatic summaries are marked there and are not used for claims below.

## Request 1: a source for one network or area only?
**Verdict: partly.** For one **area**, yes; for a **network** (the 7 Yeo networks) with a rhythm measure, no source found.
- **Stagg 2009** (tDCS, human motor cortex): GABA about 9–11% lower in a left motor region, 11 people, no control region. Later studies (Tremblay 2016, Nwaroh 2020) did not see the effect; abstract only.
- **Resting GABA vs same-area rhythm** (Muthukumaraswamy 2009, Edden 2009, Gaetz 2011): across people, in visual and motor cortex, gamma and beta only. A GABA-raising drug (Muthukumaraswamy 2013) did not change induced gamma.
- **Monkey local infusion** in one or two areas (Kuravi 2018, Garwood 2023): band power changes, direction depends on the band.
- **Mismatch with our experiment:** we change inhibition by 20% across a network and read alpha; the sources change a small area and read gamma or beta. Not comparable in size or band. Searches for local noradrenaline with EEG and for TMS with MRS plus oscillations returned nothing; that is a search limit (about a dozen queries), not proof of absence.
- **For the demo:** keep "experimento do modelo, hipótese" on the one-network result.

## Request 2: is weak spreading a known Jansen-Rit property?
**Verdict: undetermined.** No paper changes one region in a Jansen-Rit network with ISP and delays at rest and measures the reach.
- At low coupling, Jansen-Rit nodes follow mainly their own input, and remote effects grow with coupling (Kazemi 2022, Ahmadizadeh 2018; read through automatic summaries of most of the PMC text, so treat as indicative). So the 023 result is the expected picture for a weakly synchronised state, but that does not show our coupling is right.
- Rival explanation: ISP re-balances each region's inhibition and may cancel spreading by design (Abeysuriya 2018, abstract only, Wilson-Cowan).
- Our alpha 0.9 cannot be compared with the 2026 paper's K = 1.44 until the paper's matrix normalisation is checked (K is a fitted global coupling, see audit F/G).
- **Checks Code can run, no new parameters:** rerun `local` at several alpha values; an ISP-off control at the old typical point; freeze C4 outside the changed network; report the response without the 0.2 Hz / 0.5 mV cutoff.
- **Demo wording:** "neste modelo, neste ponto de repouso", never "regiões quase não se influenciam no cérebro".

## Corrections for Code (from the reading audit)
1. **Down syndrome EEG direction.** Hamburg 2021 finds no different mean alpha peak (10.32 vs 10.27 Hz, p = 0.224); only peak variance and power differ. Use Geiger 2024 and Goeldner 2022 for the `eeg_check` direction (absent or reduced alpha peak, prominent theta near 4 Hz, slower spectrum; Goeldner is adolescents). This also resolves my 020 point 6: the Down verdict labels must come from `eeg_check` with these sources.
2. **Parameter labels.** `nicotine-2023` (alpha 0.4), `acetylcholine-2021` (alpha 0.6, beta 0.3) and `isp_params` (rho 3.5, tau 0.5) are executor choices, not paper values: label as hypothesis. Coronel-Oliveros 2021 has no conduction delays or velocity: the 8 m/s and the delays are ours; its matrix is AAL-90, ours Schaefer-100. C4,min has no value in the 2026 paper; 3.375 is our hypothesis. K in that paper is a fitted parameter.
3. **Demo text.** "Mapa real de conexões" is wrong (group-average tractography, 326 people); "17% mGlu5" is a 9-region mean of binding potential, not receptor density; do not say Hansen's atlas is cortical only (its analyses are). See notebook Round 12.
4. **Code comment.** `cortex.py` line 24 calls OpenNeuroDerivatives CC0, but the ds000114-fmriprep `License` field is empty; only source ds000114 is CC0. Check which one feeds the folds and credit accordingly.
5. **Credits and licence files.** Add the HCP acknowledgement sentence (copy from the HCP page) and citations, Gorgolewski 2013, Esteban 2019, Fischl 1999 and TemplateFlow, the CC BY-NC-SA link beside Hansen, FreeSurfer Part B with its prefaced sentence, and a LICENSE for original code plus a note that derived data is CC BY-NC-SA 4.0. HCP terms (page of 2013-04-26, read through an automatic summary): no identifying or contacting participants; data and derived data only redistributed under the same terms. Whether the top-5 extract needs its own notice is for the owners to check in ConnectomeDB. Not legal advice.
6. **LEMON.** Do not use `name_match.csv` (links INDI IDs to originals). Preprocessed EEG is 1–45 Hz, so delta near 1 Hz and gamma near 45 Hz are less reliable.

## Not read in real text (kept marked)
Williams 2023 (bioRxiv blocked), Deco 2018, Gendra 2024, Schaefer 2018, Jansen-Rit 1995 (closed), Herzog 2026 (closed), Du 2023 (closed), Le 2026 (open; to read in Edge), the HCP terms and LEMON agreement texts, and the Purves chapters (the book can only be searched, not browsed).
