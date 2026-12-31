# 026 answer: public assistant texts, 20 suggested questions, relative-health block

Written by the chat Claude, 2026-12-31. No code, `text.js` or `ask.js` changed. I did not test the real assistant (it is not connected); this review is of the texts and of coverage in the PT-BR guides.

## Request 1a. `askprivacy`, `asklead`, `byai`

- `askprivacy` (PT: "Sua pergunta passa pela Cloudflare e vai para a Groq, a empresa da IA. Não escreva dados pessoais nem detalhes de saúde. Nós não guardamos perguntas nem respostas."). Good and plain. Two fixes:
  - "Nós não guardamos" is a claim about the project only. Cloudflare and Groq have their own handling that we do not control. I have **not** read either company's data policy in this round, so we cannot say what they keep. Say only what is ours:
    - PT: "Sua pergunta passa pela Cloudflare e vai para a Groq, a empresa da IA. Não escreva dados pessoais nem detalhes de saúde. O projeto não guarda perguntas nem respostas; as duas empresas têm regras próprias, que não controlamos."
    - EN: "Your question goes through Cloudflare to Groq, the AI company. Do not write personal data or details of your health. The project does not keep questions or answers; the two companies have rules of their own, which we do not control."
  - The worker counts use with a daily-changing mark made from the address. That is minimal, but it is processing of something derived from an address. If the site will be used by people in Brazil, the data-protection law (LGPD) may apply to it. I am not a lawyer; ask someone before connecting it. Add one honest line: "Para limitar o uso, guardamos por um dia uma marca que não mostra seu endereço." (only if that is true of the code).
- `asklead` ("A IA procura nos guias do projeto e responde com o que está neles. Se não achar, ela deve dizer."): "deve dizer" admits it may not. Better: "A IA procura nos guias do projeto e responde com o que está neles. Se não achar, deveria dizer que não achou. Confira sempre nos trechos."
- `byai` ("Escrito por IA. Pode errar: confira nos trechos abaixo."): good. Keep.

## Request 1b. Do our guides answer the 20 suggested questions?

Checked by searching the PT-BR guides 01 to 07 for a key term of each question (sinapse, hormônio and dopamina were searched in a second pass). A hit means the term appears in the guide; **I did not read each passage again to confirm it answers the question in full**, so treat "yes" as "the material is there".

| Question (PT) | Where | Note |
|---|---|---|
| O que é o potencial de ação? | guide 01 | yes |
| Para que serve a mielina? | guide 01 | yes (white matter, insulation; glia types are in the notebook) |
| Como o neurotransmissor sai da sinapse? | guide 01 | yes (reuptake, breakdown) |
| O que um inibidor de recaptação faz? | guide 01 | yes |
| Diferença entre receptor ionotrópico e metabotrópico? | guides 01, 02 | yes |
| Por que a dopamina pode ter efeitos opostos? | guide 01 | yes |
| O que é agonista e antagonista? | guide 01 | yes |
| O que o manual diz sobre a serotonina? | guide 01 | yes, "manual" = textbook; consider saying "o livro-texto" |
| Diferença entre hormônio e neurotransmissor? | guides 01, 02 | yes |
| O que o manual afirma sobre a ocitocina? | guides 01, 02 | yes; the answer must keep "é tida como" |
| O que faz a amígdala na resposta ao medo? | guide 02 (04 also) | yes, with LeDoux caveats (animals, correlational human evidence) |
| Quais são as teorias da emoção? | guide 02 | yes: James-Lange, Cannon-Bard, Schachter-Singer |
| O que o BPND do PET mede? | guides 01, 02, 03 | yes |
| O que é GABA+ na ressonância? | guides 01, 03, 04 | yes |
| O que é uma massa neural? | guides 01, 05, 07 | yes |
| Onde este modelo erra? | guide 07 | yes, but the guides do not yet contain the LEMON comparison (people have 39 to 48% alpha, model 95%; theta and beta of older people). The page text does. Add a short "Where the model is wrong, compared with people" passage to guide 07 or the assistant will answer from older material. I can write it (it is a guide change, not code). |
| O que os estudos de MRS acharam no autismo? | guides 02, 03, 04 | yes, with the "not one truth" framing |
| Por que a hipótese de inibição na síndrome de Down é incerta? | guide 04 | yes (Goeldner 2022 EEG target engagement, no clinical gain; Geiger 2024 EEG points the other way) |
| O que Willett 2023 mostrou? | guide 05 | yes; numbers flagged "a conferir" |
| Por que um decodificador piora com o tempo? | guide 05 | yes (recalibration; the guide's interpreter analogy is marked "não é da fonte") |

So 19 of 20 are answered by the material; the one weak spot is "Onde este modelo erra?" until the LEMON comparison goes into guide 07. Two wording notes: "manual" for "livro-texto" (two questions) may confuse (a manual is usually a how-to); suggest "livro-texto".

## Request 2. Keeping every question about a relative's health away from the AI

Your instinct to keep questions about **the person's own** health and crisis phrases away is right. For **relatives**, my view: the block is too wide but the cost of a wrong answer is also high, so narrow it by the kind of request, not by the topic.
- Keep blocked, with a guidance message: a request that asks the AI to explain, interpret or judge **a specific person's** condition, symptoms, test result, treatment or prognosis (a relative included): "meu pai tem X, o que isso significa?", "minha irmã faz Y, é normal?". The guides compare groups and say nothing can be used for diagnosis, so any answer would either dodge or overreach.
- Allow: general questions that happen to mention a relative as context but ask about the science ("meu primo tem síndrome de Down; o que os estudos mostram sobre inibição?"), because the answer would be the same as for the general question. Easiest rule: if removing the relative leaves a question the material answers, answer that, add the "not for diagnosis" line, and do not repeat the personal detail.
- The two checks (browser and worker) should stay identical, as now. Because they are phrase patterns, they will both over-block (harmless) and under-block (a person can phrase it differently). So keep the guidance text honest: "Não consigo ajudar com a saúde de uma pessoa específica. Posso explicar o que os guias dizem em geral." and never claim the filter catches everything.
- Do not store the blocked text anywhere (as now).
This is a judgement on design and wording, not medical or legal advice.

## Open
- Real answers from Groq were not tested by anyone. Before publishing, someone should run all 20 questions and read each answer against its passage.
- Cloudflare and Groq data policies were not read.
