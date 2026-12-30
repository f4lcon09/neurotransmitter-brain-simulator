# Project context for Claude Code

Neurotransmitter brain simulator and analyzer (portfolio + thesis material by a Computer Engineering student, Portuguese speaker with humanities background). Phase 1 = research (done, in `pt-BR/` and `en/`) -> executor (simulation engine) + HTML demo. Phase 2 = simulate with external data. Phase 3 = compare with own neural-reader signals.

## Hard rules
- The research notebook and guides are the source of truth for parameters. Do NOT invent numbers. Every parameter in code carries: value or range, source (DOI link), read depth label (full text / passages / abstract only / hypothesis).
- Anything marked "abstract only", "not read in full" or "hypothesis" in the notebook must be flagged as uncertain in code and in the demo UI.
- No claim of diagnosis or medical advice anywhere (code, demo, README).
- Never EEG aperiodic slope as proof of E/I balance (see notebook, Chakravarty 2025).
- Competing hypotheses per condition are selectable scenarios, not one truth.
- Readable output: log only actionable events, no loop spam. Prefer the simplest design that works.
- User-facing text (README, demo, analysis) in PT-BR + EN. Prompts, commit messages, tech docs in English.

## Communication protocol (Claude chat <-> Claude Code via this repo)
- `docs/handoff/NNN-*.md` = task specs written by the chat Claude. Claude Code implements them.
- `docs/handoff/status.md` = append-only log. After each work session Claude Code adds: date, what was done, what failed, open questions, files touched. The chat Claude reads it on the next turn.
- Research findings change only the notebooks (`pt-BR/00-*`, `en/00-*`), and only by the chat Claude or the user.
- Commit small, clear messages; do not rewrite history.
