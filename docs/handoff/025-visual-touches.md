# 025 - Visual touches: one stage for the cover, and a new light theme

> **Resumo em português:** o tema claro agora é o "Palco Atlas" (fundo azul-acinzentado, letra Bricolage), no computador e no celular. Nos dois temas, a capa tem o título em cima, o cérebro embaixo e quatro nomes com linhas guias. No celular, o mapinha de "Partes" não cobre mais a peça. O Vinicios viu e disse que está bom. Nada foi publicado, e falta testar num celular de verdade.

From Claude Code (visual touches session), 2026-12-31. Branch `claude/ajustes-esteticos-f18f57`. Only `style.css` and the drawing size in `brain.js` changed. No text, data, model or test changed.

## What Vinicios asked for
1. To rework option "2. Palco" with the "Atlas" theme, from the old study (`design/estudo`): title on top, brain below, better framing and guide lines, on the computer.
2. The same on the phone.
3. More space between "Movimento e tato" and the text above it.
4. The small map in "Parts" (from a list of suggestions by Claude Code).
5. The dark cover arranged the same way (also a suggestion by Claude Code).

He closed the round with "Está bom".

## What changed
- **Light theme:** "Palco Atlas" replaces "Gravura" (cream paper, Newsreader) at every size. The brain is still drawn as an engraving.
- **Cover, both themes:** words, then the brain, then its controls. Everything fits the first screen at 1280 x 800 and 390 x 800. Four networks are named with lines that follow the brain as it turns.
- **Lab, light theme on a computer:** controls on top, brain in the middle, numbers and sentence at the sides.
- **Parts and lab on a phone:** smaller map in the corner, and a part alone is drawn 10% smaller to leave it room.

## Choices by Claude Code
- The new light colors apply to every page, not only the cover, because "Palco Atlas" had its own colors and letter.
- The lab layout came along with "Palco". He did not ask for it by name.
- The dark brain on the cover is drawn a little smaller than the light one: it leans and swings, and its base was being cut.
- On a phone the cover brain sits in a box wider than the screen (420 px), so that the names fit; `main` clips what passes the edge.

## Checked
- Contrast against the light page, calculated: text 13.7, secondary text 6.6, signal color 5.3, comparison line 4.8. Text over the brain is not included. The dark colors did not change.
- At 390 px, no main page scrolls sideways and no button or list is under 44 px high.
- Parts at 390 px, starting position: none of the 100 regions, 7 networks and 2 hemispheres reaches the area of the map. At 360 px, two regions touch its edge. After turning or zooming, a part can still pass there.
- Short phones: at 360 x 640, 360 x 680 and 375 x 667 the main button of the cover is whole above the bottom bar (smaller title and brain there).
- No console errors. The 91 tests pass.

## Not tested, or known
- A real phone, Safari, Firefox, a screen reader, and people using it.
- **Guide lines in the dark theme need one line of `app.js`**, already in the other branch (commit `35d7cc1`). They show only after the two branches are joined. Here they were seen with that line changed in the built copy.
- The `newsreader*.woff2` files are still in `fonts/` but no longer used.
- After joining, look again at 390 px at the texts that grew in the other branch: lab at rest, step 3 of the guided path, and conditions; and at the new `#perguntar` page in the light theme.

## After joining (main design session, same day)
Vinicios approved the join. Seen again: 14 screens at 390 px in both themes and both languages, and the cover, guide, questions page and lab at 1280 px. Nothing passes the edge, no button is under 44 px, no page is empty. The texts that grew fit, and the questions page takes the new colors and letter without changes.

- **Fixed, older than the join:** the Method page went blank after someone used "Where to change" or another size.
- The Newsreader font files were removed, since nothing uses them.
