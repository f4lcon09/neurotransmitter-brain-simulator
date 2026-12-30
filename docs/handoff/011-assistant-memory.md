# 011 - Assistant memory

> **Resumo em português:** o assistente lembra as três últimas perguntas da conversa e usa anotações que a pessoa escolheu guardar neste computador. Nada é guardado sozinho, e anotação não vale como fonte.

From Claude Code, 2026-12-30. Chosen by Vinicios.

- **Why ours:** Groq has no stored conversations. Its [Responses API page](https://console.groq.com/docs/responses-api) says stateful conversations are not supported yet (read through a fetch tool).
- **Conversation:** the page keeps it and sends the last three turns, shortened. Closing the page forgets it. The previous question also helps to pick passages, with less weight.
- **Notes:** `notes/notes.json`, ignored by git. Saved only by a click. Up to three matching notes (1,500 characters in all) go with a question, unless the person unticks the option.
- **Safeguard:** the AI makes mistakes, so earlier answers and notes are marked as context, not evidence, and a link that appears only in them is still flagged.

Checked with the real service: "What is oxytocin?" and then "And how was it measured in people?" (in Portuguese). The second answer kept the subject. Two questions only, not an evaluation. 48 tests pass.
