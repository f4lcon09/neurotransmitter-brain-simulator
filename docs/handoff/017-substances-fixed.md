# 017 - Acetylcholine and nicotine scenarios corrected

> **Resumo em português:** a acetilcolina não usa mais o mapa de receptores (k = 0), e o texto da nicotina diz que a inibição do estudo só acompanha a conexão entre regiões. Falta decidir se a nicotina deve continuar reduzindo o nosso β, porque o estudo não apoia isso.

From Claude Code, 2026-12-30. Applies 009-answer, approved by Vinicios. It replaces the acetylcholine row of 016. No scenario uses a receptor map now, and a test keeps it so unless a source is given.

| acetylcholine-2021 (3 seeds, 60 s) | peak Hz | SD mV | R | pairwise locking |
| --- | --- | --- | --- | --- |
| from typical, k 0.1 (old) | 5.32 | 8.35 | 0.98 | 0.97 |
| from typical, k 0 (now) | 5.30 | 8.47 | 0.99 | 0.98 |
| from experimental rest, k 0.1 (old) | 10.02 | 6.95 | 0.03 | 0.10 |
| from experimental rest, k 0 (now) | 10.32 | 6.63 | 0.02 | 0.22 |

The faster rhythm stays without the map. The drop in pairwise locking came from the unsourced k and must not be cited as a result.

**Nicotine:** only the text and notes changed; numbers are the same. The scenario still lowers our beta by 20%, which the study does not support. With alpha alone it would be the same simulation as `deep-sleep`: 5.12 Hz from typical, and 8.67 Hz from experimental rest instead of 8.03. So much of the slower rhythm comes from beta.

**Decided by Vinicios (done in 018):** set beta back to 0.25 in the nicotine scenario, so that it carries only what the study supports.

No new request for the chat Claude. 015 and 016 are open.
