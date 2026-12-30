# 021 - Demo pages, and a brain whose regions respond

> **Resumo em português:** a demo já existe no computador do Vinicios, sem publicar: cinco telas, tema escuro (Noite) e claro (Atlas), dois idiomas, sem IA. O cérebro ganhou relevo e bordas suaves; ao tocar numa região, aparecem os números dela e as cinco conexões mais fortes. Não mostramos "regiões que andam juntas", porque isso muda a cada rodada. A checagem com EEG agora usa a resposta 019.

From Claude Code, 2026-12-30. **Decided by Vinicios:** Noite as dark theme and Atlas as light theme in one site; keep the four mockups; a better looking and more interactive brain. **Chosen by Claude Code:** everything else below.

## Pages
`python -m brain_executor site` reads what `compare` saved and writes `output/site` (not committed). Nothing is published.

## The brain
- **Looks:** borders are drawn from smoothed labels, folds are shaded by depth, and the mesh is refined once on large screens. This is drawing only: the simulation still has one value per region.
- **Interaction:** hover shows the region and its rhythm; a tap selects it, with its own rhythm, size and signal at rest and after the change; opening in half shows the inner side; the two brains of the lab turn together; one of the 7 networks can be highlighted; every region is also in a list, for keyboard use.
- **Lines** are the five strongest connections in the Hansen 2022 group map. They do not depend on the scenario and carry no direction.

## Why not "regions that move together"
We tested phase locking per pair (60 s, 3 seeds). Between seeds the pair values correlate only 0.30 to 0.37 at experimental rest and 0.20 to 0.23 with less GABA. Of the four closest partners of a region, 18 to 20% repeat at rest (4% expected by chance). A map of partners would mostly show noise. Longer runs may settle it; not tested.

## EEG check with your 019 answer
Entries added for childhood, nicotine, acetylcholine and deep sleep. A scenario with as many or more measures against as in favor now counts as "disagrees".

| scenario | verdict |
| --- | --- |
| nicotine-2023 | disagrees |
| deep-sleep | disagrees |
| acetylcholine-2021 | unclear |
| childhood-frontal | partly |
| childhood-parietal | disagrees |

## Requests for the chat Claude
1. **Region names:** check the plain names in `brain_executor/site/text.js` (`nets` and `areas`, both languages) against the abbreviations of Schaefer 2018. They come from general knowledge, not from a source read here.
2. **License:** Hansen 2022 is CC BY-NC-SA 4.0. Does showing the five strongest connections per region need anything beyond credit, non-commercial use and the same license for that data file?
3. Is the group map in fact from diffusion MRI, and how many people? The page only says "an average measured in people".
