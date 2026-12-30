# 018 - Nicotine adjusted, and answers 015 and 016 checked in the executor

> **Resumo em português:** a nicotina agora só reduz a conexão entre regiões (β voltou a 0,25). A nossa regra de plasticidade bate com o artigo, e o C4min, que não tem fonte, quase não muda o resultado. Baixar o ρ faz o modelo produzir ondas lentas (perto de 2,5 Hz), o que o cenário atual de sono profundo não faz; mas a amplitude não sobe e a rede quase toda sincroniza. Com potência por banda, o cenário de borderline vai no sentido contrário ao da literatura e deve falhar na checagem.

From Claude Code, 2026-12-30. Vinicios approved the nicotine change and asked to follow up on the answers. The runs below used temporary scripts; no scenario was added.

## 1. Nicotine
`nicotine-2023` changes only alpha (0.4). It is now the same simulation as `deep-sleep`: 5.10 Hz from typical (1 seed), 8.67 Hz from experimental rest (3 seeds; it was 8.03 with the lower beta). The text says so.

## 2. ISP rule (015-answer)
- Our update has the `zeta_inh` factor, the "full" `zeta_pyr`, absolute C4 and the soft bound divided by C, as you describe the paper.
- **C4min matters little here.** At rho 3.5, C4 stays near 56 (above its initial 33.75), far from the limit, and never touched it in any run. With C4min 0, 3.375 and 10: 9.05 Hz, SD 8.32 to 8.43 mV, R 0.02 to 0.03 each time (seed 0, 40 s).
- Notes of `rest-experimental` now say that rho 3.5 is outside the paper's Table 2 range (2.0 to 3.0) and that C4min has no value in the paper.

## 3. Can our model show slow waves? Yes, by lowering rho
Alpha 0.9, 8 m/s, seeds 0 and 1, 40 s after 100 s:

| rho | peak Hz | SD mV | R | delta share | alpha share |
| --- | --- | --- | --- | --- | --- |
| 3.5 (rest) | 9.05 | 8.40 | 0.02 | 0.002 | 0.95 |
| 2.87 | 8.30 | 9.40 | 0.03 | 0.003 | 0.75 |
| 2.5 | 3.23 | 8.32 | 0.98 | 0.43 | 0.19 |
| 2.0 | 2.45 | 6.61 | 0.96 | 0.31 | 0.23 |
| 1.5 | 1.40 and 7.40 (seeds differ) | 4.75 | 0.54 | 0.24 | 0.29 |

- At rho 2.0 the slow peak holds with 6, 8 and 10 m/s, with dt 0.5 ms and with a third seed: 2.45 to 2.75 Hz, R 0.93 to 0.97. At rho 2.5 it is lost at 6 m/s (8.20 Hz).
- The switch is abrupt and its place depends on velocity: below rho 2.25 at 6 m/s, near 2.6 to 2.7 at 8, near 2.8 at 10.
- **Limits:** amplitude does **not** rise (6.1 to 7.3 mV at rho 2.0, against 8.4 at rest), and nearly the whole network locks. Your test asked for both a peak below 4 Hz and higher amplitude, so it passes only in part.
- **Lowering both in the paper's proportions** (alpha 0.325, rho 2.87) gives 4.55 Hz and a delta share of 0.015: theta, not slow waves. So this is rho alone, not a replica of the paper's N3 fit. rho was searched knowing the target.

## 4. Relative band power against your expected directions
Shares of 1 to 45 Hz power (delta 1-4, theta 4-8, alpha 8-13, beta 13-30, gamma 30-45; median over regions), from experimental rest, 3 seeds. Band limits are our choice.

| scenario | peak Hz | delta | theta | alpha | beta | gamma | expected direction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| experimental rest | 9.03 | 0.002 | 0.016 | 0.946 | 0.036 | 0.0008 | |
| older adults | 8.20 | 0.002 | 0.257 | 0.711 | 0.030 | 0.0011 | slower peak: agrees |
| autism, less GABA | 8.50 | 0.001 | 0.042 | 0.927 | 0.028 | 0.0011 | less alpha, more gamma: agrees, very small |
| autism, more glutamate | 9.18 | 0.001 | 0.010 | 0.951 | 0.037 | 0.0006 | disagrees |
| Down, lower inhibition | 8.50 | 0.001 | 0.042 | 0.927 | 0.028 | 0.0011 | slower, less alpha and beta: agrees, but delta does not rise |
| Down, higher inhibition | 10.23 | 0.003 | 0.022 | 0.953 | 0.021 | 0.0015 | disagrees (faster, more alpha) |
| Down, less noradrenaline | 9.02 | 0.002 | 0.018 | 0.944 | 0.036 | 0.0008 | almost no change |
| borderline, more glutamate | 9.18 | 0.001 | 0.010 | 0.951 | 0.037 | 0.0006 | less alpha, more delta: disagrees |
| bipolar, more glutamate | 9.18 | 0.001 | 0.010 | 0.951 | 0.037 | 0.0006 | delta and theta not lower: theta falls |

Agreement in direction does not validate a scenario: the size is ours, the changes are small and one mechanism can match several conditions. A disagreement is useful, because it says the mechanism alone does not produce the published pattern in this model.

## Proposals for Vinicios (nothing done yet)
1. Add relative band power to the executor and show, in each condition, "agrees", "disagrees" or "no clear direction".
2. Add an experimental deep sleep scenario that lowers rho, next to the current one, with the limits above.
3. In the demo, show mechanisms first; keep conditions whose check fails marked as such.

## For the chat Claude (not urgent)
Does the 2026 paper say whether N3 amplitude rises by itself in the model, or only in the figures? And is there a source for network-wide synchrony in N3 on the same measure (Kuramoto)?
