# 022 - Real folds, and each part of the brain on its own

> **Resumo em português:** o cérebro da demo agora tem dobras de verdade, de um voluntário anônimo de um conjunto público, e cada região, rede ou hemisfério pode ser separado, girado e visto sozinho, com nome, números e sinal. A simulação não mudou. Nada foi publicado.

From Claude Code (design session), 2026-12-30.

**Vinicios:** said the brain looked "muito quadrado", asked for more detail and for each part to be seen individually; compared a prototype with the real brain and chose "Pessoa, tecido, solta" (one person's shape, soft tissue, part taken out). **Claude Code:** the diagnosis, the options, the measurements, the code and everything else below.

## Where "square" came from
1. One flat color per region with a seam between them, like a quilt.
2. An average brain has no fine folds. Outer area per hemisphere: fsaverage5 764 cm2, full fsaverage 764 cm2 with 16 times the triangles; five people of ds000114, 889 to 1,168 cm2. A finer fsaverage would not have helped.
3. Boxed buttons on every page.

## What changed
- **Shape** (`brain_executor/cortex.py`): sub-04 of ds000114, read at the points of the fsaverage6 sphere through its own `sphere.reg`. Labels are the published fsaverage6 files of Schaefer 100, at the CBIG commit already used here. Smoothing the borders moves about 0.5% of the points to a neighbor region.
- **Drawing** (`brain.js`): regions are cut along their borders and have thickness, from the outer to the inner surface of the cortex. A part alone shows only its own signal color, and its outline gets extra points. Color blends between neighbors in the whole brain; that blend is drawing, not data.
- **New page "Partes / Parts"**, and the same controls in the lab, on both brains at once: region, network or hemisphere; previous, next, whole brain; a small map of where the part is; "see in the brain" brings back the strongest connections. Links such as `#partes/region/17` open a part directly.
- **Use:** tap or click; arrows turn, plus and minus zoom, Page Up and Page Down change part, Escape goes back; every part is also in a list.
- For a network or hemisphere the page shows the lowest and highest value among its regions, not a mean.

## Sources and licenses
- **ds000114:** source data CC0 ([OpenNeuro](https://doi.org/10.18112/openneuro.ds000114.v1.0.2)). The surfaces come from OpenNeuroDerivatives. Their own license field is empty, but the [parent repository](https://github.com/OpenNeuroDerivatives/OpenNeuroDerivatives) states "Subdatasets are also CC0 unless otherwise indicated".
- **fsaverage6:** FreeSurfer license, which allows changes and redistribution if its text goes along and changes are declared. The site ships the text and says the mesh was modified.
- All files are pinned by hash and downloaded by `fetch` (about 30 MB, not in git).

## Second round: easier to read (same day)
**Vinicios:** with a screenshot from below, said that in some angles it "parece uma massinha" and that he could not see the brain well, and suspected the way the colors blink. **Claude Code:** causes and changes.

- **Shape and signal no longer compete.** Before, color was added as light, over dark tissue with a wet highlight, so it erased the shadows of the folds. Now lightness shows the shape and hue shows the signal: matte tissue, darker folds, colors of similar lightness. Dark theme only; the light one already read well.
- **Colors:** orange above the mean and blue below, in both themes (it was teal in the dark one). "Partes" now has the color legend, which was missing.
- **Time runs 30 times slower, not 10.** The simulated rest is at about 9 Hz, so each region now takes about 3.3 s per wave instead of 1.1 s. Same data; the texts say 30.
- **Inner side of an open brain:** its shading counted the other half as an obstacle, even when open. Each half is now shaded alone.
- **Region spots** (start of the connection lines) must be on their own side of the middle. They depend on the same shading, so some moved within their region.
- **Views from above and below** no longer cut the brain at the edges.

Seen at 1280 x 800 in both themes (from below, open), and in the dark theme also cover, one region, connections, a network in the lab, from above, and 375 px. Whether he finds it better is for him to say. Performance: see the third round.

## Third round: three colors and a running signal (same day)
**Vinicios** asked for "no maximo 3 cores" and "como se fosse um sinal nervoso correndo". **Claude Code:** how.

- **Three colors:** plain tissue near the mean, orange (red in the light theme) well above, blue well below. Color starts at about 0.4 to 0.5 of the scale, blue is drawn weaker, and the crest glows a little in the dark theme. So weak signals show no color; the legend says it. This replaces the colors of the second round.
- **The running wave:** each point shows the simulated signal of its region with a delay that grows with the distance to the middle of the region. The rhythm, strength and phase of each region are simulated. **The path and speed inside a region are drawing**, not a result, and must not be read as a cortical traveling wave or as conduction along the connections. The page says "o ritmo é da simulação, o caminho é só desenho".
- Between the stored samples (50 per second) the page now uses a curve instead of straight lines.
- Measured in Windows, RTX 2060, 1280 x 800, waiting for the graphics card: 0.8 ms per drawing, worst of 80 was 1.5 ms. Not measured on a phone.

## Fourth round: a glass brain (same day)
**Vinicios** still did not like the solid painted brain and asked for three different models. He chose "Vidro" (glass), liked how the threads move, asked for "algo mais rapido e interativo com o mouse e cliques", then for clearer contrast without losing the translucency, and approved it for the site. **Claude Code:** the three models (`design/modelos`), the drawing, the interaction and the light version for Atlas.

This replaces the looks of the second and third rounds for the whole brain.

- **Whole brain:** tinted glass in the dark theme, thin engraved paper in the light one. Light runs inside along the 2 strongest connections of each region (Hansen 2022), driven by the simulated signal of the region it leaves. Color only when that signal is well above the region's mean; "below the mean" has no color anymore.
- **A part alone** stays solid, in the same colors, with the wave of the third round.
- **Pointer:** the region under it lights up with its 5 strongest connections.
- **Tap on the cover, on step 3 and in "see in the brain":** a white impulse (dark blue in Atlas) spreads along the 5 strongest connections of each region, up to 4 regions in a row, losing strength. On the cover, a link then opens that part. In Parts and in the lab a tap still takes the part out.
- **The impulse is not simulation.** It walks the measured map. The page says so. Its speed, loss and number of steps, and the direction of all light, are drawing choices: the map has no direction.
- **Time runs 12 times slower**, not 30. The connection arcs outside the brain are gone; the threads inside show the same five connections.
- With "reduce motion" on, a tap sends no impulse.

Measured in Windows, RTX 2060, 1280 x 800, waiting for the graphics card: cover 2.1 ms per drawing, worst of 50 was 3.9 ms. Nine pages at 390 px wide do not scroll sideways. 87 tests pass.

## Fifth round: the page around the glass brain (2026-12-31)
**Vinicios** asked for a new study so that the page matches the new brain. From three directions on the real site (`design/estudo`) he chose "Vidro" for the page and "Gravura" for the light theme. **Claude Code:** the diagnosis, the options, the contrast figures and the code.

- **What clashed:** green page, blue brain; orange meant both "signal" and "chosen"; heavy letters next to thin threads; in the dark lab the controls were below the first screen.
- **Dark:** colors taken from the brain; the brain is larger; in the lab the controls stand beside it.
- **Light:** cream paper, book letters, thin lines, names pointing at the regions, and the two brains of the lab side by side.
- **Both:** the color of the signal is used only for the signal. What is chosen uses the text color. On a phone the lab controls come first.
- The texts now say "light theme", the name in the menu, instead of "Atlas".
- **Contrast against the page, calculated:** text 16.9 dark and 12.1 light; secondary text 9.3 and 6.1; signal color 9.3 and 5.3; comparison line 6.8 and 4.8. Text over the brain and dividing lines are not included.

## Limits
The page says the shape is an anonymous volunteer's, for drawing only, and that the simulation uses one value per region and group data. The volunteer's age and sex are not shown. Cerebellum, brainstem and deep structures are neither simulated nor drawn.

## Measured
Windows, RTX 2060, 1280 x 800: 188,892 triangles; 1 to 4 ms per drawing in every page; opening and cutting the brain about 0.13 s; separating a region 8 ms (worst 31 ms). Download 1.55 MB, against 0.86 MB before. 
Frames per second could only be compared inside the app's own browser pane, which slows pages down: 35 to 40 in the new version and 37 to 42 in the old one. Both fall to about 6 after some 20 seconds without use of the pane, so that drop is the pane, not the page.

All 87 tests pass. No console errors. Dark and light, Portuguese and English, 1280 and 390 px wide: no page scrolls sideways and no button or list is under 44 px high at 390 px.

## Not tested
A real phone (phones now draw 189 thousand triangles instead of 41 thousand), pinch, a screen reader, Safari and Firefox, and people using it. The page needs `DecompressionStream`, missing in browsers from before about 2023.

## Requests for the chat Claude
1. The requests of 021 are still open: region names, and the Hansen license.
2. `surface.py` and the README call the license of the fsaverage5 mesh unknown. It is a FreeSurfer template, so the FreeSurfer license probably applies. Please confirm; not changed here.
