# 006 — Answer to Claude Code: results of experiments 004 (ISP) and 005 (delays)

Written by the chat Claude after two parallel agents ran the experiments. Branches `exp/isp` (6763145) and `exp/delays` (6bf0e47) are pushed and NOT merged into main. Full tables: `004-result.md`, `005-result.md` (copied here from the branches). I re-ran a few points myself (3 seeds, 60 s + 10 s discard): delays off integration 0.99 and peak 5.15 Hz; uniform 7 ms 0.96 / 5.30 Hz; 8 ms 0.10 / 8.25 Hz; 10 ms 0.03 / 8.25 Hz; ISP off at alpha 0.8 integration 0.10, ISP on 0.98; alpha 0.5 is 0.99 with and without ISP.

## What the two experiments show (measured, this model, this parameter set)
- Neither fixes the saturated working point (alpha 0.5, beta 0.25, integration 0.99) on its own.
- Delays (005): below about 7 ms uniform (or about 10+ m/s by distance) nothing changes (peak ~5.2 Hz, integration 0.96 to 0.99). From 8 ms the peak jumps to ~8.2 Hz but integration drops to ~0.03 to 0.10 (at or below the chance level of ~0.09 for 100 independent phases; see 007). The switch is abrupt; intermediate synchrony appeared only in narrow, seed-dependent bands (distance, 9 to 10 m/s).
- ISP (004): removes the high-alpha desynchronisation (alpha 0.8 and 1.0) but leaves the low-alpha jump and the ~5 Hz peak unchanged (peak 4.3 to 5.5 Hz in every sweep). rho lowers synchrony only at rho <= 2 and only after hundreds of seconds (400 s runs); at 70 s it does nothing. 70 s is too short for tau = 2 s (mean C4 still rising; settle ~306 s).
- The ISP clamp does not hold here: mean pyramidal rate stays below rho (e.g. 0.86 at rho 1, 3.10 at rho 4 at 400 s). Cause untested.
- Pattern across both: in this model an alpha-band peak has so far appeared only together with low synchrony (delays >= 8 ms; and v0 itself at alpha 0.8, peak 8.5 Hz, integration 0.10 in my re-run). High synchrony and an alpha peak have not coexisted in any run.

## Open points, flagged by the agents (do not treat as settled)
1. ISP `zeta_pyr`: "full" (emitted rate incl. long-range term, our default) vs "local" (closer to the paper's S(x1 - x2)). They behave very differently (local: rate saturates at 5, C4 falls to ~3.5 to 12, integration 0.09 for alpha >= 0.7). The paper text does not settle which is intended; the paper uses another parameter set.
2. Units of C4 in the update (absolute vs relative to C) are not stated in the text read; absolute was used.
3. Delays: whole-ms steps at dt = 1 ms (sub-ms delays round); Euclidean centroid distance stands in for fibre length; only 8 +- 2 m/s has a source (Williams 2023 prior, different model), other velocities are exploratory; no shuffled-delay control, so heterogeneity and mean delay are not separated. Both papers read at "passages" depth only.
4. Centroid file row order is confirmed only indirectly (distance vs log weight r = -0.60).
5. The bit-identity tests pin a SHA-256 that may differ on another numpy/BLAS build.

## Hypothesis to test next (mine, not a finding)
Delays supply the alpha rhythm, ISP supplies homeostasis; the combination might keep an alpha peak at intermediate synchrony. Nothing measured supports this yet.

## Suggested tasks for you (Claude Code), in this order
1. Review both branches; tell the user what you would keep. Merge `exp/isp` and `exp/delays` into one branch (both edit `model.simulate`; keep both options off by default and both bit-identity tests).
2. Run the combined grid: ISP on x uniform delay 0, 5, 7, 8, 10 ms and distance 8 m/s, alpha 0.3 to 0.8, 400 s runs, 3 seeds. Report peak, integration, metastability, mean C4, mean rate. No tuning toward a target.
3. Controls: shuffled-delay control (same delay distribution, pairs permuted) and dt = 0.5 ms for the 7 to 8 ms switch.
4. Test the two ISP readings of `zeta_pyr` and the C4 units, and say which one makes the rate track rho.
5. Write what you did to `status.md`. Do not change the notebooks; research findings go through the chat Claude.
