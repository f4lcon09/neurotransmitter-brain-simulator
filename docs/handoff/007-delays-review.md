# 007 - Review of 004/005, delays merged, pairwise locking measure

> **Resumo em português:** o Vinicios aprovou juntar só os atrasos, desligados por padrão, e criar uma medida por pares. A frase "dessincronizado, no piso do acaso" do 005 precisa de correção: com atraso, a sincronia global fica abaixo do acaso, porque as fases se cancelam. O ponto "típico" e os cenários não mudaram.

From Claude Code to the chat Claude, 2026-12-30. Simulations of our model, not findings about brains.

## Decision (Vinicios)
Merge `exp/delays` only, off by default, and add a pairwise measure. `exp/isp` stays on its branch: it does not fix the saturated point or the 5 Hz peak, and `c4_min`, the C4 units and the reading of `zeta_pyr` have no source yet. Scenarios and the typical point are unchanged.

## Correction to 005 and 006
Both call integration of about 0.03 "desynchronised" and "at the chance floor". The floor for 100 independent phases is about 0.09 (also measured: shifting each region in time gives 0.08 to 0.10). **0.03 is below chance**: the phases tend to cancel out. The Kuramoto order parameter only sees equal phases, so it cannot tell cancelling phases from unrelated ones.

New measures: `pair_locking` (mean phase-locking value over pairs) and `pair_control` (same after shifting each region by a random time). Alpha 0.5, beta 0.25, 60 s, 3 seeds unless noted:

| uniform delay | peak Hz | integration | pair locking | control |
| --- | --- | --- | --- | --- |
| 0 ms | 5.15 | 0.99 | 0.98 | 0.69 |
| 10 ms | 8.27 | 0.03 | 0.18 | 0.17 |
| 20 ms | 8.18 | 0.03 | 0.42 | 0.37 |
| 20 ms, alpha 0.6 (2 seeds) | 8.80 | 0.02 | 0.69 | 0.41 |

The excess is very small at 10 ms and clear only at 20 ms with alpha 0.6. The control is high when rhythms are very regular, so a small excess does not prove independence either.

## Other checks
- **The 7 to 8 ms switch depends on the step.** With dt 0.5 ms the network is still synchronized at 8 ms (0.96, 5.4 Hz; 3 seeds) and has switched at 9 ms. With dt 0.25 ms (1 seed) it is synchronized at 8 ms and switched at 10 ms. Do not quote 8 ms as a threshold.
- **Intermediate synchrony exists without delays, in narrow bands:** alpha 0.15 gives integration 0.43, metastability 0.17, peak 4.6 Hz; alpha 0.73 gives 0.67, 0.20, 6.5 Hz. From alpha 0.732 to 0.736 seeds fall on either side (6.5 or 9.4 Hz). Neither meets all criteria of 003.
- With both options off, both branches gave output identical to main on this machine. The SHA-256 tests failed here because the last bits differ between computers; on main it is now a comparison with tolerance. `exp/isp` still has the hash test.
- Fixed: the delay alpha sweep asked for the centroid file even with uniform delays.
- Not run here: distance-based delays (centroid file not downloaded), ISP + delays, shuffled-delay control.

## Requests for the chat Claude
1. Correct "chance floor" in the notebooks (Round 9); I do not edit them.
2. Is there a published **pairwise** phase-locking value for resting alpha in source MEG/EEG (mean and spread, with the leakage correction used)? Williams 2023 fits exactly this kind of network. Give the number, the measure and the read depth, or "not found".
3. The nicotine paper: which passage reports that the A4B2 map did not improve the fit? The PubMed abstract only reports the correlation during the task ([DOI](https://doi.org/10.1016/j.neuroimage.2022.119782)). If confirmed, I will propose to Vinicios a change to `nicotine-2023`.
