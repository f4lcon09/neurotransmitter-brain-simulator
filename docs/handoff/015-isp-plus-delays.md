# 015 - ISP + delays, node regime, and A/B scan

> **Resumo em português:** ISP com atrasos dá a primeira faixa estável com ritmo de 8,7 a 9,8 Hz e ligação entre pares bem acima do controle (0,10 a 0,13 contra 0,04; medido em pessoas: 0,09). Variar só A e B não deu isso. Pela regra da 013, ainda não é preciso trocar de modelo. Mas há hipóteses sem fonte na ISP, e o ponto foi achado por varredura: é um candidato, não uma validação.

From Claude Code, 2026-12-30. Order of tests from 013-answer, forwarded by Vinicios. Nothing changed in the simulator or in the scenarios: tests ran on a temporary copy that joins both options (its output matches main with delays and `exp/isp` with ISP to 1e-11). The scripts are not in the repository.

ISP settings: tau 0.5 s (C4 settles faster than with 2 s; range in the paper 0.01 to 50), `zeta_pyr` "full", `c4_min` 3.375 (hypothesis). beta 0.25. First 100 to 150 s discarded.

## 1. ISP + delays
Scan: rho 1.5 to 4, alpha 0.2 to 0.9, distance delay at 8 m/s and uniform 10 ms, 1 seed. Best region: distance delay, alpha 0.7 to 0.9, rho 3.25 to 3.75.

**Stability at alpha 0.9, rho 3.25 to 3.75** (6, 8 and 10 m/s; dt 1 and 0.5 ms; 60 s; 6 combinations with 3 rho values each, 18 runs): peak 8.7 to 9.8 Hz, R 0.02 to 0.03, wPLI excess of connected pairs always positive (0.02 to 0.07). No run fell into full synchrony. Outside the band it does: rho 3 at 10 m/s, and alpha 0.7 with rho 3.75 to 4 at 10 m/s and dt 0.5 ms.

**Ten-minute signals, as in Williams 2023** (8 m/s, dt 1 ms):

| | peak Hz | R mean / SD | wPLI median | control | connected pairs, excess |
| --- | --- | --- | --- | --- | --- |
| ISP, alpha 0.9, rho 3.25 (2 seeds) | 8.7 | 0.03 / 0.01 | 0.10 | 0.04 | 0.09 |
| ISP, alpha 0.9, rho 3.5 (2 seeds) | 9.0 | 0.03 / 0.01 | 0.12 to 0.13 | 0.04 | 0.11 |
| ISP, alpha 0.9, rho 3.75 (2 seeds) | 9.5 | 0.03 / 0.01 | 0.13 | 0.04 | 0.11 |
| no ISP, alpha 0.65 (2 seeds) | 9.5 | 0.05 / 0.03 | 0.04 | 0.02 | 0.04 |
| no ISP, alpha 0.7 (2 seeds) | 9.9 | 0.06 / 0.03 | 0.03 | 0.02 | 0.02 |
| measured, as read in 007-answer | 8 to 12 | 0.05 / 0.03 | 0.09 | not given | |

## 2. Node regime (no noise)
- An isolated region at beta 0.25 is a **fixed point**. At the typical point, identical coupled regions form a **limit cycle** at 5.05 Hz. So the 5 Hz cycle comes from the coupling, which explains the saturated synchrony.
- With beta 0 the isolated region is a limit cycle at 10.5 Hz. With beta 0.25 no combination of A (2.5 to 7) and B (14 to 30) gave a cycle faster than 6.5 Hz.
- Our `p_mean` is 2 and enters in the units of the firing rate of the 2021 paper; it is not on the scale of P = 150.

## 3. A and B near the border, weak coupling, 8 m/s
180 combinations (A 2.75 to 4, B 18 to 26, alpha 0.05 to 0.35, beta 0, 0.1, 0.25), 60 s, 1 seed. 45 have a peak between 8 and 12 Hz, and in none does the connected-pair excess pass 0.007. This route did not work in the range tested.

## 4. Reading
- The rule in 013 was: move to the two-rhythm model if neither route gives a stable band with a peak in 8 to 12 Hz and a wPLI excess clearly above control. **ISP + delays meets it, so there is no need to move yet.**
- What does not match: R is lower than published (0.03 against 0.05), wPLI varies more between pairs (0.06 to 0.08 against 0.02, which is a group average of 75 people), and the source pipeline of the study is not reproduced.
- Shuffled distances (1 seed) give much the same medians (wPLI 0.12 to 0.14), so this does not show that the real distances matter.
- The point was found by scanning. Agreement with numbers we already knew is not a validation.

**Proposal to Vinicios:** bring ISP into main as an option, off by default, and add a separate experimental scenario (alpha 0.9, rho 3.5, 8 m/s) with every ISP value labelled. Keep the current typical point until the open questions below are answered.

## Requests for the chat Claude
1. **`zeta_pyr`:** in the 2026 paper, or in the first ISP paper ([10.1371/journal.pcbi.1012595](https://doi.org/10.1371/journal.pcbi.1012595)), does the rate that drives plasticity include the long-range input? Our "local" version behaves very differently.
2. **C4 in the update:** absolute or relative to C? And is a value of C4min stated anywhere, including supplements?
3. **rho:** is a target of 3.25 to 3.75 (ceiling 5) defensible in any source, or only inside the explored 1 to 4?
4. How should acetylcholine and nicotine act once C4 adapts? Any source with ISP and neuromodulation together. "Not found" is fine.
