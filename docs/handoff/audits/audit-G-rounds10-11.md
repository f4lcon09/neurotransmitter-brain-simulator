# Audit G — Rounds 10–11 and guide-only sources (draft, not committed)

Read from REAL full text (PMC via PubMed full-text tool, plus Chrome for Williams 2023), not from WebFetch summaries. Date: 2026-12-31.

## Resumo em PT-BR (o que importa)

**Erros reais encontrados (corrigir):**
1. **Hamburg 2021 / Síndrome de Down — frequência do pico alfa.** O artigo NÃO acha pico alfa diferente: occipital SD 10,32 Hz vs TD 10,27 Hz, F(1,47)=1,52, p=0,224. O que difere é a **variância** do pico (F(24,24)=59,98 occipital; 29,15 frontal; p<0,001) e a potência (menos alfa/beta, mais delta/teta). A linha do caderno sobre o Hamburg está certa; o **item (6) do resumo da Rodada 10** ("só envelhecimento e síndrome de Down têm direção clara no pico alfa") **exagera para Down**. Corrigir para: "Down: potência mais lenta (mais delta/teta, menos alfa/beta); pico médio sem diferença significativa, só mais variável".
2. **Nicotina (PMC2788071).** Linha 419 junta duas coisas. O **resultado do estudo** (22 homens, fumar cigarro de tabaco, não nicotina isolada) é só: frequência alfa dominante sobe, de forma generalizada. "Menos delta/teta, mais beta, alfa sobe ou desce" vem da **introdução** (literatura prévia), não do experimento. Escrever assim.
3. **Coronel-Oliveros 2026 (PMC13183287).** "Conectividade cai no N3 (K = 0,52 contra 1,44)": K é parâmetro **ajustado** de acoplamento global, não conectividade medida. A conectividade funcional empírica e simulada cai no N3 (Fig. 9) — frase separada. **C4,min não tem valor no texto nem na Tabela 2**; o 3,375 do caderno é hipótese nossa (já marcada assim; manter). Banda delta do artigo = 0,5–4 Hz. Parcelamento AAL90 com 82 áreas (inclui hipocampo/amígdala), logo "só córtex" não vale.
4. **Neo 2023 (PMC10721649).** Números conferem, mas faltam duas ressalvas: o gama relativo g=1,06 vem de **apenas 2 estudos**; olhos fechados vs abertos modera alfa relativo, delta relativo e beta absoluto. Sem análise de frequência de pico (confirmado).
5. **Davis 2025 (PMC12009513).** O grupo borderline tem **MDD comorbido**; 18 por grupo (5 homens, 13 mulheres cada); resultado não muda com idade/medicação. O caderno omite a comorbidade.
6. **Dois "Thomson 2024".** NBR (autismo, meta-análise, PMC11602446) e Cerebral Cortex (trajetórias 5–35 anos, PMC10908220). Rotular 2024a/2024b. No Cerebral Cortex, a ANCOVA por faixa etária foi significativa só para tCr, tCho e Glx; a queda de GABA+ aparece nas trajetórias e nas razões GABA+/tCr. Região: parietal posterior (o "sobe na infância" do Porges é frontal — regiões diferentes).
7. **Cellier 2021 (PMC8249779).** Registro **olhos abertos**; 96 pessoas, 116 visitas, 2,95–24 anos. Conferir se o caderno diz isso.
8. **Ishii 2024 (PMC12713994)** é revisão; o critério (0,5–2 Hz, >75 µV, ≥20 % da época) vem do manual AASM (Iber 2007). Citar a fonte primária.
9. **Smart 2019 (PMC6451701)**: números conferem (74 voluntários, 25 H/49 M, 20±3,0 anos; 17 % maior em homens; PFC p<0,01, estriado p<0,001, hipocampo p<0,05; sem relação com fase menstrual). Só resumo+tabela via PMC; **continua "resumo"**. Amígdala não significativa (p=0,062).

**Rebaixado/aberto:** Adams 2020 e Cerebral Cortex 2022 (PMC9712698) só resumo; Janiukstyte 2023 é "olhos fechados" (confirmado), 17 controles, mas a banda gama "30–47,5 Hz" não foi achada no texto salvo; Williams 2023 — N=75 olhos abertos, N=30 validação, 148 regiões Destrieux conferidos, mas **0,05±0,03 (Kuramoto) não reconferido** (texto da página cortado antes dos Resultados).

## Table (English)

| Source (PMCID) | Notebook claim (line) | Real text says | Verdict | True read depth | Suggested sentence |
|---|---|---|---|---|---|
| Coronel-Oliveros 2026 (PMC13183287) | ISP rule, K 1.44→0.52, C4,min 3.375 (~380–390) | Rule τ·dC4/dt=ζ_inh(ζ_pyr−ρ)(C4/C−C4,min/C)^β, β=1; C4 starts 0.25C; C4,min unvalued; ρ=2.5 [2,3] Hz, τ=2 s, r^α=0.5, K∈[0,3], C=135; wake K=1.44, ρ=2.56; N3 K=0.52, ρ=2.1; AAL90→82 areas; no delays; Fig 9 slow high-amplitude N3 | CONFIRMED with 2 wording fixes | full text | "No N3 o acoplamento global ajustado cai (K 1,44→0,52); a conectividade funcional simulada e a empírica também caem." |
| Stasinski 2024 (PMC11637364) | wFIC inside sigmoid, delays | S[y1−wFIC·y2]; delays = tract length/5 m/s; 84 ROIs; TVB | CONFIRMED | full text | — |
| Moran 2011 (PMC3149050) | isoflurane lowers EPSP, raises IPSP | Same; rodent LFP, A1/PAF | CONFIRMED | full text | note: rodent |
| Shaw 2020 (PMC7762824) | ketamine: alpha down, gamma up | Same, via AMPA/NMDA connections L2/3→interneurons and L5 self-gain | CONFIRMED | full text | — |
| Adams 2020 (PMC7046325) | tiagabine, MEG DCM | Abstract only | NOT VERIFIED | abstract | keep "só resumo" |
| Thomson 2024a NBR (PMC11602446) | ACC g=−0.4 p<.05; Glu/Glx ns | Same; does not survive p<.01; GABA/NAA lower, strongest in children, limbic | CONFIRMED | full text | label 2024a |
| Thomson 2024b Cereb Cortex (PMC10908220) | GABA+/Glx fall in childhood | 86 people 5–35 y (31/22/33); posterior parietal; tCr, tCho rise; ANCOVA sig. only tCr, tCho, Glx | CONFIRMED + nuance | full text | label 2024b; state region |
| Davis 2025 (PMC12009513) | BPD mGluR5 higher (FPEB) | VT up: vs HC p=.009 d=0.84 (18.43 %); vs MDD p=.03 d=0.69; n=18/group; BPD has comorbid MDD | CONFIRMED, omission | full text | add comorbidity |
| Neo 2023 (PMC10721649) | BPD EEG meta-analysis | 41 studies, 1246 vs 1455; rel. alpha g=−0.35 p=.013; abs gamma g=0.37 p=.049; rel gamma g=1.06 from 2 studies; EC/EO moderates | CONFIRMED + caveats | full text | add 2-study + EC/EO caveat |
| Su 2024 (PMC11375681) | bipolar EEG alpha mixed | 10 studies, NOS 5.6/9; alpha up 4, down 4, NS 2; mostly absolute power | CONFIRMED | full text | — |
| Hamburg 2021 (PMC8518326) | Down: slower EEG | Slower power yes; mean alpha peak NOT different (10.32 vs 10.27 Hz, p=.224); variance differs | MISMATCH in R10 summary item 6 | full text | see PT-BR item 1 |
| Ishii 2024 (PMC12713994) | N3 criteria | Review restating AASM | MISATTRIBUTED | full text (review) | cite AASM/Iber 2007 |
| Cellier 2021 (PMC8249779) | aperiodic slope/offset fall; peak freq rises | 96/116 visits, 2.95–24 y, eyes open; peak freq not power rises | CONFIRMED | full text | state eyes-open |
| Miskovic 2015 (PMC4554821) | alpha peak up with age, slow power down | 269 children 7–11 y, eyes closed 1 min; absolute spectral density falls esp. slow; peak alpha up; relative density shifts up | CONFIRMED | full text | age range 7–11, not "adolescence" |
| Cereb Cortex 2022 (PMC9712698) | sex-specific age trends | Abstract only | NOT VERIFIED | abstract | keep |
| Janiukstyte 2023 (PMC10439201) | normative maps, 17 controls | 17 controls, eyes-closed, relative power, source-localised; author confirmed Janiukstyte et al.; gamma band edges not found | CONFIRMED (n, EC) | full text | check gamma edges |
| PMC2788071 | nicotine: delta/theta down, beta up, alpha freq up | Study: 22 men, smoking tobacco, dominant alpha frequency up widely. Rest = intro literature | PARTIAL | full text | see item 2 |
| Sci Rep 2017 (PMC5515842) | scopolamine: delta/theta up, alpha/beta down | Intro cites this as prior literature; Fig 1b shows same in their data | CONFIRMED | full text | — |
| Donepezil (PMC3169575) | alpha/beta down, delta up | Exp1: alpha/beta down; Exp2 replicated + delta up; healthy older adults | CONFIRMED | full text | — |
| Smart 2019 (PMC6451701) | mGlu5 17 % higher in men | Confirmed numbers | CONFIRMED | abstract+table | keep "resumo" |
| Williams 2023 (Chrome, ScienceDirect) | N=75, 148 regions, eyes open, N=30 | Confirmed; Destrieux 148; wPLI; Kuramoto OP used. Kuramoto 0.05±0.03 not seen | PARTIAL | methods only (page cut) | mark value unverified |
| Coronel-Oliveros 2021 (PMC7924765) | JR, 90 regions, α/β/r0 sweeps | AAL90 incl. subcortical; transitions at α=0.3, 0.8; r0=0.33 with α=0.6 | CONFIRMED | partial text | — |

## NOT checked in this pass (honest list)
Foulds 2015 (PMID 25491928), Merkin 2021 preprint, Deco 2018, Du 2023 (closed), Coronel-Oliveros 2022/23 (NeuroImage 119782; DOI→PMC gave none), Babayan 2019 (not saved), Jansen-Rit 1995 (closed), guide 06 DOIs (aur.70314, hbm.24201, s12021-026-09839-5, biopsych.2022.08.004, nbd.2021.105316, PNAS 2514202122/2532072123, 09540261.2017.1397607, pain.0000000000001641, science.abd0380, jn.00445.2023), Kuramoto 0.886/√N claim (guides 03/07), Crossref DOI-title check. These stay at their current labels until another agent or Chrome pass reads them.
