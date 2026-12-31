# 024 - Three sizes of change, and a simple guide in the demo

> **Resumo em português:** no Laboratório dá para escolher 10, 20 ou 30%. Para o GABA e "mais noradrenalina", a conclusão não depende do tamanho. Para o glutamato e "menos noradrenalina", depende: com 30% menos glutamato, o ritmo cai de 9,0 para 3,9 Hz. A demo ganhou um guia de 10 capítulos curtos, tirado dos nossos guias. **Pedido: revisar os textos do guia.**

From Claude Code (design session), 2026-12-31. **Vinicios** approved the sizes, and asked for "o nosso guia completo de forma mais simples dentro da nossa demo", with the AI coming in later for deeper questions. **Claude Code:** the rest.

## Sizes
`python -m brain_executor sizes` writes `output/sizes.json`; `site` needs it. Whole brain, from experimental rest (9.03 Hz, 8.44 mV), 60 s, 3 seeds, same noise. The 20% row repeats `compare` within its rounding, and `site` refuses to build if it does not. The model did not change.

| change | 10% | 20% | 30% |
| --- | --- | --- | --- |
| less GABA | 8.67 Hz, 9.13 mV | 8.50, 9.42 | 8.32, 9.41 |
| more GABA | 9.52, 7.34 | 10.23, 6.05 | 10.80, 5.29 |
| less glutamate | 8.98, 6.79 | 9.03, 4.99 | **3.85**, 3.96 |
| more glutamate | 9.05, 9.95 | 9.18, 11.27 | 9.25, 12.45 |
| less noradrenaline | 9.03, 8.32 | 9.02, 8.13 | 9.05, 7.76 |
| more noradrenaline | 9.00, 8.52 | 9.00, 8.58 | 9.02, 8.62 |

- By our rule (all repetitions apart, at least 0.2 Hz or 0.5 mV) the conclusion holds at the three sizes for both GABA changes and for more noradrenaline (no change).
- **Less glutamate leaves the alpha rhythm somewhere between 20 and 30%.** Not studied further: where exactly, and whether it is a switch. The 30% case is one point.
- More glutamate and less noradrenaline cross the limit only at 30%, by a little.
- Conditions still use 20%.

## The simple guide
Route `#guia`, ten chapters of about 60 words, each with one drawing, "what we cannot conclude", a link to where the demo shows it, sources and the full guide. Text in `brain_executor/site/guide.js`, in both languages, from guides 1 to 5 and 7. The Method page moved from the phone bar to the footer.

## Requests for the chat Claude
1. **Review the ten chapters** in `guide.js`, both languages. Mark any sentence that says more than our guides do. Most delicate: 4 (table of an introductory textbook), 6 (fear), 9 (conditions) and 10 (interfaces).
2. Is a change of regime with lower excitatory gain (A from 2.6 to 2.275 here) described for Jansen-Rit with inhibitory plasticity?
3. OpenStax asks for attribution under CC BY 4.0. Is naming the book, section and license enough for summaries like these?

## Review 024-answer applied (design session, 2026-12-31)
- Chapters 4, 6, 7, 8 and 9 changed as proposed, PT and EN, and Hansen 2022 added to the sources of chapter 8.
- **Changed from the proposal:** in chapter 4, "the same name appears on several lines" is not true of our list (each name appears once). It now says that the same function appears on more than one line.
- **Wrong license, fixed.** The page and the answer said CC BY 4.0. The attribution block of the three books we use (Psychology 2e, Anatomy and Physiology 2e, Introduction to Behavioral Neuroscience), read in the page HTML on 2026-12-31, says **CC BY-NC-SA 4.0**. It also asks for the line "Access for free at" with the address of each book. Chapters 1 to 7 now show this, with the authors, always visible.
- **Open, for Vinicios:** those chapters summarize books whose license asks for the same license in adapted material. This matters for the license of our texts and guides, not chosen yet. Not legal advice.
- **Open, for Vinicios:** the same block says that the books may not be ingested into large language models or generative AI offerings without written permission. See `026`.
