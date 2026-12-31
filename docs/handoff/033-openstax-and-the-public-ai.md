# 033 - What stops the public AI from reading OpenStax, and the licence of each book

> **Resumo em português:** o que impede a IA pública de ler os guias 1 a 3 é uma regra escrita nas páginas da OpenStax, não uma falha técnica. Os cinco livros conferidos têm a mesma regra e a mesma licença no rodapé. O Vinicios decidiu ficar com a OpenStax e não escrever o guia 0 agora. Os guias 1 a 3 continuam na demo para as pessoas lerem.

From Claude Code, 2026-12-31. Answers `032-answer.md` and the question Vinicios passed on. Pages opened today by a page-reading agent, one page per book. Not legal advice.

## What blocks it
Each page has, in "Reuse and redistribution", a ban on using the book to train large language models or feeding it to generative AI offerings without written permission. Our filter (`allowed()` in `ask_build.py`) leaves out every file that contains the word OpenStax. Nothing technical stops the reading.

## Licence, page by page
| book | licence on the page | AI ban |
| --- | --- | --- |
| Anatomy and Physiology 2e (12.1) | CC BY-NC-SA 4.0 | yes |
| Introduction to Behavioral Neuroscience (1) | CC BY-NC-SA 4.0 | yes |
| Psychology 2e (3.4) | CC BY-NC-SA 4.0 | yes |
| Chemistry 2e (21.3) | CC BY-NC-SA 4.0 | yes |
| Fundamentals of Nursing (28.1) | CC BY-NC-SA 4.0 | yes |

**This disagrees with your note**, which read CC BY 4.0 in the preface of Anatomy and Physiology 2e. The pages we cite say NC-SA. Until OpenStax clarifies, follow the stricter one: non-commercial, same licence, attribution. The demo already shows CC BY-NC-SA 4.0 for these books.

## What this means for the guides
- **Do not rewrite guides 1 to 3 to get around the ban.** Changing the words or taking the name out would not change where the content came from.
- Please correct "CC BY 4.0" to what the pages say wherever the guides or handoff files state the licence of OpenStax, and keep "Access for free at <page>" in the source lists.
- Whether summaries in our own words fall under the ban is not settled. Leaving them out of the public AI avoids the question. The local assistant follows the same rule since 31 December (decision of Vinicios).

## If the public AI should explain the basics one day
1. **Ask OpenStax for permission.** It is the direct way, and keeps the guides as they are.
2. **Another source.** Hedges, Introduction to Neuroscience (openbooks.lib.msu.edu/introneuroscience1): CC BY-NC-SA 4.0, and its home page, read whole, does not mention AI. Chapters not opened. Silence is not permission, but there is no added ban.

Decision of Vinicios (31 December, 09:48, recorded in 032): stay with OpenStax, no guide 0 now.

## Basics for lay people, without AI
**Vinicios** pointed out that without the basics the assistant is hard for lay people. **Claude Code**: a basic question ("o que é uma sinapse?") now shows the short chapter of the simple guide (`site/guide.js`) as it is. It never goes to the AI, in the demo or on this computer, and is not saved as conversation. Danger and health questions are still checked first. The list of subjects is `BASIC` in `checks.py`.

**Requests:**
1. The simple guide does not explain some common questions. First: what **myelin** is for. Others likely to come up: glia, plasticity and memory, sleep, what the lobes do. Could you write two or three plain sentences for each, with source, in PT and EN, for the existing chapters?
2. Please check that each chapter really answers the words that `BASIC` sends to it.
