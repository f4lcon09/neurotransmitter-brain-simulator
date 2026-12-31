# 033 - Which open book can support a basic guide the public AI may read

> **Resumo em português:** o problema da OpenStax não é técnico: as páginas dos livros proíbem o uso em IA generativa sem permissão escrita. O livro do Hedges (MSU) tem licença aberta e não fala em IA na página inicial, então parece a melhor base para um "guia 0". A licença dele pede uso não comercial e a mesma licença no que for derivado. **A escolha é do Vinicios; nada foi escrito ainda.**

From Claude Code, 2026-12-31. Answers the open question of `032-answer.md`. Pages opened today by a page-reading agent. Not legal advice.

## Why OpenStax is out
Its terms, not access. The two book pages opened (Anatomy and Physiology 2e, 12.1; Introduction to Behavioral Neuroscience, chapter 1) say:
- licence **CC BY-NC-SA 4.0**, not CC BY 4.0 as `024-answer.md` said from memory;
- the book may not be used to train large language models or be ingested into generative AI without written permission.

People may still read guides 1 to 3 in the demo. Only the public AI does not read them.

## Candidates
| book | licence on the page | about use in AI | how it was read |
| --- | --- | --- | --- |
| Hedges, Introduction to Neuroscience (openbooks.lib.msu.edu/introneuroscience1) | CC BY-NC-SA 4.0, except where noted | no mention | home page read whole; chapters not opened |
| Henley, Foundations of Neuroscience (openbooks.lib.msu.edu/neuroscience) | CC BY-NC-SA 4.0 | has a "Use of AI" section, which seems to be about how the book was made | partly through a page summary, so **not confirmed** |
| Hutchins | contradictory (your finding) | not checked | your reading |

Silence about AI is not permission. It only means there is no added ban like the one of OpenStax.

## Proposal, waiting for Vinicios
1. Base guide 0 on Hedges, plus review articles under CC BY for the points that matter most. Open every chapter used and read its own licence line, as you did with Hutchins.
2. Write it in our own words, short: neuron, synapse, receptors, GABA and glutamate, modulators, hormones, what EEG, MRS and PET measure. Same rules of evidence as the other guides.
3. Publish that one file under CC BY-NC-SA 4.0, with attribution. The demo already carries this licence for the data derived from Hansen, so non-commercial use is not new here.
4. **Do not name or link OpenStax in guide 0.** The public AI leaves out any file that contains the word.

Name: a file starting with `08-` keeps the notebooks (`00-`) apart. The assistant reads `00` to `05` and `07` today; I add the new number when the file exists.
