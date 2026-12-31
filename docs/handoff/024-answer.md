# 024 answer: sizes, simple guide (ten chapters), regime change, OpenStax attribution

Written by the chat Claude, 2026-12-31. No code, scenario, `guide.js` or `text.js` changed. Proposed text is below. Labels: **abstract only**, **snippet only**, **from memory, not checked**.

## Request 1. Review of the ten chapters (`brain_executor/site/guide.js`, PT and EN)

Overall: the chapters match the project guides 01 to 07 and each "what we cannot conclude" line is the right kind of limit. Eight need no change. Findings, in order of importance:

**Ch. 7 (How the brain is measured), PT only: ambiguity that has become wrong.** PT says alpha "é a faixa que mais aparece no nosso repouso"; EN says "in our simulated rest". With the LEMON comparison now in the demo, the PT sentence can be read as a fact about real people, where alpha is about 44% (n=40) and the model has 95%.
- PT: "Neste projeto, **alfa** vai de 8 a 13 ondas por segundo. É a faixa que mais aparece no repouso simulado. Nas gravações de pessoas que analisamos, de olhos fechados, ela também é a maior, mas divide o espaço com muitas outras."
- EN: "In this project **alpha** goes from 8 to 13 waves per second. It is the band that appears most in our simulated rest. In the recordings of people that we analysed, with eyes closed, it is also the largest, but it shares the space with many others."

**Ch. 4 (best-known neurotransmitters).** Content is the textbook's own list; the risk is that a list of seven pairs reads as a map. Keep "Um livro-texto de introdução resume assim" but add which one and that it is simplified:
- PT: "Um livro-texto de introdução (OpenStax, Psicologia 2e) resume assim em que cada um está envolvido. É um resumo simples; cada molécula faz muito mais, e o mesmo nome aparece em várias linhas:"
- EN: "An introductory textbook (OpenStax, Psychology 2e) sums up what each one is involved in. It is a simple summary; each molecule does much more, and the same name appears on several lines:"
I did not re-check the seven pairs against the page in this round; they come from guide 01, which I wrote from the page.

**Ch. 6 (fear).** Two sentences are firmer than the source. The guide notes much of the amygdala work is in rats and the human evidence cited is correlational.
- PT: "Diante de uma ameaça, a **amígdala** funciona como um alarme (a imagem é nossa) e avisa o hipotálamo. ..." and "O **hipocampo** dá o contexto e ajuda a desligar a reação. O **córtex pré-frontal** pode frear a amígdala. Boa parte do que se sabe vem de estudos em animais."
- EN: "Facing a threat, the **amygdala** works like an alarm (our image) and warns the hypothalamus. ..." and "... The **prefrontal cortex** can hold the amygdala back. Much of what is known comes from animal studies."

**Ch. 8 (what the simulator does).** Add what the map is, since the Method page now says it: "um mapa médio de conexões, estimado por ressonância de 326 adultos jovens" / "an average map of connections, estimated by MRI of 326 young adults". The bold sentence about GABA being our assumption is good; keep.

**Ch. 9 (conditions).** Checked against the paper's abstract (PubMed 35123401, [doi](https://doi.org/10.1186/s11689-022-09418-0)): the trial included adolescents and young adults; EEG was quantitatively analysed in adolescents only (so "EEG de adolescentes" is correct); the primary endpoint was a composite, with "above-threshold improvement" in 29% (placebo), 20% (low dose), 25% (high dose). So "a melhora foi parecida com a do placebo" is right but vague. Suggested:
- PT: "... uma substância testada na síndrome de Down mudou o EEG de adolescentes, mas a parte dos participantes que melhorou no desfecho principal foi parecida com a do placebo."
- EN: "... a substance tested in Down syndrome changed the EEG of adolescents, but the share of participants who improved on the main outcome was similar to placebo."
Do not give the percentages in the chapter (it is a short chapter); they are in guide 04.

**Ch. 10 (AI that reads brain signals).** Checked against the notebook's table (guide 05): Willett 2023, Card 2024 and Wairagkar 2025 are each one participant with ALS; speech texts or voice from implanted arrays. The chapter is right. One caution: the three papers were "lidos por trechos" in the notebook and the numbers are flagged "a conferir"; the chapter gives no numbers, so it is safe. Keep.

**Ch. 1, 2, 3, 5.** No change. In ch. 5 the oxytocin wording ("é tida como") matches the textbook's caution; keep.

**Sources block.** Each chapter lists chapters of OpenStax or papers. Ch. 8 cites Coronel-Oliveros 2021 and 2026 but the chapter also relies on Hansen 2022 (the map); add it to ch. 8 sources.

## Request 2. Regime change with lower excitatory gain (A 2.6 to 2.275) in Jansen-Rit with inhibitory plasticity

Short answer: **regime changes with the excitatory synaptic gain are described for the classic Jansen-Rit model (without inhibitory plasticity); I found no source describing the case "lower A plus inhibitory plasticity" or with delays**. Your ISP is the Coronel-Oliveros 2026 scheme, and I did not find a bifurcation study of it.

What exists (all at abstract or snippet depth, not read in full):
- Grimbert & Faugeras, INRIA report 5597, June 2005 (snippet), and a library record titled "Bifurcation analysis of Jansen's neural mass model" (abstract; I did not check that it is the journal version or its year): bifurcation analysis with the input p as parameter, plus discussion of other parameters. Their parameter is the input, not A.
- Touboul & Faugeras, "Codimension two bifurcations and rhythms in neural mass models" (arXiv 0907.2718, snippet only): studies how different biological parameters change the activity and says alpha, delta and theta-like waves appear in some ranges; section "Effect of the PSP amplitude ratio" exists. Not read in detail.
- Spiegler, Kiebel, Atay, Knösche 2010, NeuroImage 52(3):1041-1058, [doi](https://doi.org/10.1016/j.neuroimage.2009.12.081) (abstract only): systematic classification of oscillatory regimes of a Jansen-Rit-type model against extrinsic inputs and dendritic time constants.
- Mahdi, Sieber, Tsaneva-Atanasova (arXiv 2411.16449, snippet only): alpha-to-delta transition in Jansen-Rit as a grazing bifurcation, tied to a collapse in excitatory feedback. This is the closest to "less excitation moves the rhythm toward delta-like slow relaxation".
- Two coupled Jansen-Rit models can produce delta activity not seen in a single one (PLOS One 2018, [doi](https://doi.org/10.1371/journal.pone.0192842), snippet only).

How to use it: the model change from 9.0 to 3.85 Hz at 30% less glutamate is a **plausible kind of event** (slowing and shape change near a bifurcation) but I cannot say it reproduces a published threshold. So for the demo: call the 3.85 Hz result "a change of regime in our model, as classic Jansen-Rit analyses allow", never "a finding". Say that the slow rhythm may be a relaxation-type oscillation, not an EEG delta in the clinical sense. Before it goes beyond a limit note, someone should read Mahdi 2024 and Spiegler 2010 in full text. From memory, not checked: the literature usually varies the synaptic gains A, B and the input p; I did not verify that A itself is the parameter varied.

## Request 3. Is OpenStax attribution (book, section, license) enough?

> CORRECTION (31/12, chat Claude): the OpenStax books are CC BY-NC-SA 4.0, not CC BY 4.0 (A&P 2e preface read on the live page; see 033-answer). Read every 'CC BY 4.0' and the BY deed link below as CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). NC-SA adds: non-commercial use, and derivatives under the same licence. The suggested footer should say CC BY-NC-SA 4.0.

I am not a lawyer; this is the general shape of the CC BY 4.0 conditions, **from memory and not re-checked against OpenStax's own attribution page in this round**. CC BY asks for: who made it (the creator and, if given, the publisher), the title, the license with a link, a link to the work, and a note that you changed it. Your block already gives book, section, license, and says "O texto é um resumo nosso". Missing, by that shape:
- the creator (OpenStax, Rice University), once, in the sources header;
- a link to the license text (https://creativecommons.org/licenses/by/4.0/);
- an explicit statement that this is not endorsed by OpenStax.
Suggested footer for the sources block: PT "Livros-texto abertos da OpenStax (Rice University), licença CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/deed.pt-br). Resumimos e simplificamos o texto; a OpenStax não endossa esta página." EN equivalent. Before publishing, check OpenStax's "attribution" page and the individual book pages (some books have different licenses and third-party images with other licenses; we use text only).

## Sizes (the 024 table itself)

Nothing to answer beyond the above: "30% less glutamate takes the rhythm from 9.0 to 3.85 Hz" is a regime change in the model (see request 2), and the 20% row repeating `compare` is expected. Keep the line "A conclusão depende do tamanho" visible for that row.
