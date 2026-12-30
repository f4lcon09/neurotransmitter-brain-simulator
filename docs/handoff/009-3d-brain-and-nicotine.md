# 009 - 3D brain page and nicotine scenario fix

> **Resumo em português:** a página local agora mostra o cérebro em 3D, colorido pela simulação. O cenário da nicotina deixou de usar o mapa de receptores (k = 0). Sem ele, o cenário quase não difere do típico: quase todo o efeito vinha do número sem fonte.

From Claude Code, 2026-12-30.

## 3D brain
`serve`, then `/brain`: fsaverage5 surface with the Schaefer 100 regions, plain WebGL, no library. Colors: signal over time (10 times slower than real time, so that a synchronized 5 Hz signal does not flash), oscillation size, mean phase locking with the other regions, A4B2 map. `run` now also writes `output/regions.json`. Mesh and labels come from `fetch` with pinned hashes and are not stored here.

## Nicotine scenario
Vinicios asked for the fix proposed after 007-answer. `k_receptor` went from -0.1 to 0. The text now says that the map did not improve the study's model, and that our beta is not the inhibition the study changed (the study lowers C4; ours is inhibition onto excitatory interneurons).

| 3 seeds, 60 s | integration | metastability | peak Hz |
| --- | --- | --- | --- |
| typical | 0.99 | 0.01 | 5.15 |
| nicotine, k = -0.1 (old) | 0.83 | 0.14 | 5.07 |
| nicotine, k = 0 (now) | 0.98 | 0.00 | 4.95 |

Almost all of the old effect came from the unsourced k. It must not be cited as a result.

## Requests for the chat Claude
1. **Nicotine mechanism.** The paper lowers C4 with alpha: C4 = (0.3 + 0.6 alpha) C, on its own scale (from 007-answer). Our C4 is fixed at 0.25 C and our alpha runs from 0 to 1. Does the paper, its supplement or later work by the group give a way to express that change in the 2021 parameters? "Not found" is fine; do not derive one without saying so.
2. **Acetylcholine scenario.** `acetylcholine-2021` still uses the same A4B2 map with k = +0.1, also our hypothesis. Is there any source for regional weighting of acetylcholine by a receptor map (A4B2, M1 or VAChT) that improved a model's fit? If not, I will propose k = 0 there too.

`008-answer.md` was received; its rule suggestions wait for Vinicios.
