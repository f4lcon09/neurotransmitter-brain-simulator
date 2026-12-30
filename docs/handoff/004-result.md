# 004 result: inhibitory synaptic plasticity (ISP) on the v0 model

Branch `exp/isp`. English, technical. Nothing here is a finding about people; it is a measurement on a model. No claim that the model matches EEG, no diagnosis wording.

## What was built

- `model.simulate(..., isp=None, info=None)`. `isp=None` (default) is bit-identical to v0: test `test_isp_off_is_bit_identical_to_v0` compares the SHA-256 of the output with the hash produced by the v0 code (commit 1d2bfa1) for the same seed and inputs. The hash is platform dependent in principle (float library), so the test may need re-pinning on other machines.
- ISP on: C4 is a state per region and run, initial value `C4` of the scenario (33.75 = 0.25 C, as in the paper). Update, Euler, same step as the model, using the state before the step:
  `tau dC4/dt = zeta_inh * (zeta_pyr - rho) * ((C4 - C4min)/C)^isp_bound`, with `zeta_inh = S(C3*x0)` (the inhibitory population rate already computed in v0, slope r2).
- Parameters in `brain_executor/isp_params.json`, loaded by `params.load_isp()` through `Param` (value, range, DOI, read depth): rho 2.5 (1 to 4), tau 2 s (0.01 to 50), isp_bound 1: all "passages", source https://doi.org/10.1371/journal.pcbi.1013463 section 4.4. `c4_min` = 3.375 (0.1 x initial C4): **hypothesis**, not stated in the text read; any value from 0 to 33.75 is equally unsupported. Not in the scenario files, so scenarios are unchanged.
- Name clash handled: paper's beta_b is `isp_bound` in code.
- Clip rule: C4 below `c4_min` is set to `c4_min` and counted. Result: **0 clips in every run of every sweep** (max clip fraction 0). Note the form of the equation: at `c4_min` the right-hand side is zero, so the floor is absorbing (C4 can approach it but would not leave it); no run reached it.
- Tests: 21 pass (4 new: bit-identity, one-step equation check, bounds/finite/clip count, huge tau stays close to v0).
- Runner: `python -m brain_executor.isp_experiment {alpha|rho|tau} SEEDS SECONDS` (`output/` is git-ignored).

## Decisions and deviations (flag)

1. **zeta_pyr** (item 3 of the spec). Default `pyr="full"`: zeta_pyr is the pyramidal firing rate the model actually emits, `S_r0(C2*x1 - C4*x2 + C*alpha*x3)`, i.e. it **includes the long-range term and uses the scenario slope r0**. The paper's definition is `S(x1 - x2)` in a model without the long-range term, with its own parameter set. This is a deviation. Variant `pyr="local"` (no long-range term, `S_r0(C2*x1 - C4*x2)`) was run for the alpha sweep as a check and is closer to the paper's definition. In the "local" tables the reported rate columns are still the full (emitted) rate.
2. **Units of the C4 equation.** Copied literally: C4 in the model's units (33.75), right-hand side in s^-1 x dimensionless. The paper text I read does not say whether C4 is in absolute units or relative to C elsewhere. Wrong reading would change the speed of C4 by a constant factor, i.e. act like a change of tau. Uncertain.
3. **Different parameter sets.** The paper's rho and tau were chosen in a model with two subpopulations (A 3.9, B 26.4, a 120, b 60). Here they are applied to the v0 set (A 3.25, B 22, a 100, b 50). Whether rho 2.5 means the same thing here is not established.
4. Rate columns: "rate" is the mean over regions and time of the emitted pyramidal rate (zeta_max = 5 is the ceiling). "post-discard" averages everything after the first 10 s; "last 10 s" is the final window. C4 columns likewise (mean over regions). "C4 drift" = change of mean C4 between the last two 10 s windows, as % of the last-window value. "settle" = last time (s from start) mean C4 was farther than 5 % from its final-window value; 0 means it never left the 5 % band (so tau 10 and 50 at 70 s show 0 because C4 moved less than 5 %, not because it converged). Values are means over seeds; seed spread was small (see the raw json: second decimal or below for every column shown, checked for alpha 0.5: integration 0.9893 to 0.9899 off, 0.9891 to 0.9900 on across 6 seeds).
5. Seeds and length: spec tables use 6 seeds, 60 s kept + 10 s discard (70 s total). Convergence checks use 3 seeds and 400 s total (390 s kept, 10 s discard). All regions of one run share noise realisations per seed as in v0.

## Headline (plain)

- **Does integration still jump to 0.99 at alpha 0.5, beta 0.25 with ISP (rho 2.5, tau 2)? Yes.** 70 s: 0.990 off vs 0.990 on. 400 s: 0.986. ISP at the paper defaults does not remove the saturated working point.
- **Does ISP move the rhythm without changing coupling?** Partly, and only after a long time. At 70 s rho moves nothing (integration 0.989 to 0.990 for every rho 1 to 4). At 400 s, alpha 0.5, low rho does desynchronise: rho 1.0 gives integration 0.616 and metastability 0.303; rho 1.5 gives 0.812; rho 2.0 gives 0.954; rho 2.5 and above stay at 0.978 to 0.990. So the lever exists but needs rho at or below 2 (edge of the explored 1 to 4 range) and several hundred seconds of settling. Coupling (alpha) is unchanged in these runs; what moves is C4 (mean C4 about 70 vs 33.75).
- **"Peak about 5 Hz, not alpha" stays.** Peak frequency, ISP on (alpha sweep): 4.6 to 5.5 Hz at 70 s, 4.3 to 5.4 Hz at 400 s; rho sweep 4.7 to 5.25 Hz; tau sweep 3.9 to 5.15 Hz. It never reached 8 to 12 Hz. ISP does not change this (ISP off at alpha 0.5: 5.15 Hz).
- **ISP removes the high-alpha desynchronised branch.** Off: integration collapses to 0.10 at alpha 0.8 and 0.09 at 1.0. On (70 s): 0.983 at 0.8 and 0.876 at 1.0; (400 s): 0.991 and 0.977. The low-alpha transition (0.1 to 0.2: 0.13 to 0.92 off, 0.135 to 0.91 on) is unchanged. So the model has one fewer transition with ISP, not one more.
- **Clamp check (item d): mean pyramidal rate does NOT track rho.** See sweep b. Not tuned, as instructed.
- **70 s is not long enough** for C4 to settle at tau 2 s (see sweep c).

## Sweep a: alpha (beta 0.25), ISP off vs on

ISP off, 6 seeds, 70 s:

| alpha | peak Hz | integr. | metast. | sd mV |
|---|---|---|---|---|
| 0 | 5.52 | 0.0868 | 0.0454 | 1.78 |
| 0.1 | 5.48 | 0.13 | 0.0664 | 2.96 |
| 0.2 | 4.8 | 0.921 | 0.0202 | 6.05 |
| 0.3 | 5 | 0.973 | 0.00887 | 7.44 |
| 0.4 | 5.12 | 0.984 | 0.00825 | 8.33 |
| 0.5 | 5.15 | 0.99 | 0.00691 | 9.02 |
| 0.6 | 5.15 | 0.99 | 0.00654 | 9.45 |
| 0.7 | 5.78 | 0.948 | 0.0231 | 6.33 |
| 0.8 | 8.56 | 0.101 | 0.0521 | 1.29 |
| 0.9 | 5.7 | 0.0909 | 0.0478 | 1.13 |
| 1 | 3.2 | 0.0891 | 0.046 | 1.14 |

ISP on (rho 2.5, tau 2, pyr "full"), 6 seeds, 70 s:

| alpha | peak Hz | integr. | metast. | sd mV | rate (post-discard) | rate (last 10 s) | C4 (post-discard) | C4 (last 10 s) | C4 drift %/10 s | settle s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 5.41 | 0.0869 | 0.0453 | 1.94 | 1.1 | 1.14 | 32 | 31 | -1.26 | 26.8 |
| 0.1 | 5.46 | 0.135 | 0.069 | 3.19 | 1.49 | 1.52 | 32.8 | 32.2 | -0.632 | 0 |
| 0.2 | 4.74 | 0.91 | 0.0269 | 5.87 | 1.82 | 1.79 | 35.1 | 35.9 | 0.77 | 8.58 |
| 0.3 | 4.92 | 0.971 | 0.00859 | 7.4 | 1.95 | 1.89 | 36.5 | 38.1 | 1.64 | 35.4 |
| 0.4 | 5 | 0.984 | 0.00413 | 8.37 | 2.07 | 1.99 | 37.5 | 39.7 | 2.2 | 42.6 |
| 0.5 | 5.04 | 0.99 | 0.00485 | 9.19 | 2.18 | 2.08 | 38.5 | 41.3 | 2.66 | 46.4 |
| 0.6 | 5.01 | 0.992 | 0.00443 | 9.93 | 2.31 | 2.15 | 39.6 | 43.1 | 3.1 | 49 |
| 0.7 | 4.95 | 0.991 | 0.0154 | 10.6 | 2.44 | 2.2 | 41.3 | 45.4 | 3.46 | 50.6 |
| 0.8 | 4.83 | 0.983 | 0.0367 | 11 | 2.56 | 2.21 | 44.4 | 49.2 | 3.62 | 51.3 |
| 0.9 | 4.7 | 0.943 | 0.165 | 11.3 | 2.7 | 2.19 | 48.1 | 53.5 | 3.7 | 51.6 |
| 1 | 4.59 | 0.876 | 0.278 | 11.5 | 2.85 | 2.16 | 51.5 | 57.8 | 3.76 | 51.9 |

ISP on, 400 s, 3 seeds (ISP off at 400 s in `output/isp_alpha_3s_400.json`: same as 70 s within 0.01 in integration for alpha 0 to 0.9; peak at alpha 1.0 is 2.44 Hz instead of 3.2):

| alpha | peak Hz | integr. | metast. | sd mV | rate (post-discard) | rate (last 10 s) | C4 (post-discard) | C4 (last 10 s) | C4 drift %/10 s | settle s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 5.08 | 0.0905 | 0.0463 | 2.59 | 1.35 | 1.57 | 27.2 | 23.5 | -0.463 | 313 |
| 0.1 | 5.43 | 0.16 | 0.0829 | 3.66 | 1.63 | 1.72 | 30.8 | 29.6 | -0.0799 | 138 |
| 0.2 | 4.53 | 0.853 | 0.0609 | 5.27 | 1.7 | 1.64 | 37.7 | 38.9 | 0.0271 | 111 |
| 0.3 | 4.38 | 0.957 | 0.0191 | 6.77 | 1.71 | 1.55 | 43.7 | 48.1 | 0.116 | 233 |
| 0.4 | 4.3 | 0.978 | 0.00859 | 7.98 | 1.73 | 1.49 | 48.4 | 56.1 | 0.241 | 283 |
| 0.5 | 4.88 | 0.986 | 0.00581 | 9.02 | 1.75 | 1.45 | 52.7 | 63.2 | 0.35 | 306 |
| 0.6 | 4.97 | 0.99 | 0.00528 | 9.95 | 1.76 | 1.41 | 56.8 | 69.7 | 0.423 | 317 |
| 0.7 | 4.93 | 0.992 | 0.00609 | 10.8 | 1.77 | 1.36 | 61.1 | 76 | 0.445 | 320 |
| 0.8 | 4.8 | 0.991 | 0.0152 | 11.5 | 1.75 | 1.31 | 66.4 | 82.2 | 0.421 | 317 |
| 0.9 | 4.7 | 0.987 | 0.0645 | 12.1 | 1.73 | 1.25 | 71.7 | 88.1 | 0.375 | 311 |
| 1 | 4.55 | 0.977 | 0.116 | 12.6 | 1.72 | 1.2 | 76.8 | 93.5 | 0.324 | 303 |

Reading: integration rises at alpha 0.2 as in v0, sits at 0.99 for alpha 0.4 to 0.7, and at alpha 0.5 is 0.990 (70 s) and 0.986 (400 s). Metastability at alpha 0.5 is 0.005 (70 s), 0.006 (400 s): fully locked state, unchanged. At alpha 0.9 to 1.0 metastability rises to 0.165 and 0.278 (70 s), 0.064 and 0.116 (400 s) while integration drops, which is the only place ISP created mixed states in this sweep. Mean C4 at 400 s grows with alpha (last 10 s: 23 at alpha 0 to 94 at alpha 1.0), so the plasticity compensates coupling by raising inhibition. The rate (last 10 s) at 400 s falls from 1.72 (alpha 0.1) to 1.20 (alpha 1.0): flat-ish, not constant, and still drifting (0.3 to 0.4 % per 10 s).

Variant "local" (zeta_pyr without the long-range term), 70 s:

| alpha | peak Hz | integr. | metast. | sd mV | rate (post-discard) | rate (last 10 s) | C4 (post-discard) | C4 (last 10 s) | C4 drift %/10 s | settle s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 5.41 | 0.0869 | 0.0453 | 1.94 | 1.1 | 1.14 | 32 | 31 | -1.26 | 26.8 |
| 0.1 | 5.43 | 0.141 | 0.0726 | 3.43 | 1.56 | 1.64 | 31.8 | 30.6 | -1.38 | 30.7 |
| 0.2 | 4.9 | 0.931 | 0.0221 | 6.23 | 1.95 | 1.99 | 31.7 | 30.6 | -1.35 | 30.5 |
| 0.3 | 5.1 | 0.974 | 0.00791 | 7.44 | 2.14 | 2.19 | 31.3 | 30 | -1.68 | 36.6 |
| 0.4 | 5.21 | 0.985 | 0.00477 | 8.23 | 2.36 | 2.46 | 30.6 | 28.8 | -2.41 | 44.5 |
| 0.5 | 5.25 | 0.98 | 0.0209 | 8.32 | 2.8 | 3.32 | 29.3 | 26 | -6.02 | 57 |
| 0.6 | 5.54 | 0.361 | 0.385 | 5.16 | 4.43 | 4.99 | 23.2 | 15.5 | -17.1 | 70 |
| 0.7 | 3.52 | 0.0935 | 0.0498 | 4.88 | 4.97 | 5 | 18.8 | 12.3 | -15.8 | 70 |
| 0.8 | 2.97 | 0.0886 | 0.0458 | 4.84 | 5 | 5 | 18.1 | 11.9 | -15.6 | 70 |
| 0.9 | 2.93 | 0.0883 | 0.0456 | 4.81 | 5 | 5 | 18 | 11.8 | -15.6 | 70 |
| 1 | 2.9 | 0.0882 | 0.0455 | 4.8 | 5 | 5 | 18 | 11.8 | -15.6 | 70 |

Same variant, 400 s:

| alpha | peak Hz | integr. | metast. | sd mV | rate (post-discard) | rate (last 10 s) | C4 (post-discard) | C4 (last 10 s) | C4 drift %/10 s | settle s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 5.08 | 0.0905 | 0.0463 | 2.59 | 1.35 | 1.57 | 27.2 | 23.5 | -0.463 | 313 |
| 0.1 | 5.47 | 0.253 | 0.142 | 4.33 | 1.87 | 2.05 | 27.2 | 24.2 | -0.327 | 282 |
| 0.2 | 5.2 | 0.942 | 0.0158 | 6.39 | 2.14 | 2.3 | 27 | 23.4 | -0.521 | 317 |
| 0.3 | 5.33 | 0.942 | 0.15 | 6.93 | 2.6 | 3.98 | 24.3 | 14.1 | -9.86 | 400 |
| 0.4 | 5.28 | 0.454 | 0.433 | 7.43 | 4.02 | 5 | 15.2 | 3.82 | -1.44 | 375 |
| 0.5 | 5.25 | 0.237 | 0.326 | 7.17 | 4.63 | 5 | 10.4 | 3.54 | -0.538 | 339 |
| 0.6 | 5.47 | 0.13 | 0.182 | 6.2 | 4.91 | 5 | 7.89 | 3.49 | -0.353 | 317 |
| 0.7 | 2.27 | 0.0902 | 0.0473 | 5.39 | 5 | 5 | 6.88 | 3.47 | -0.301 | 307 |
| 0.8 | 2.24 | 0.0894 | 0.0465 | 5.21 | 5 | 5 | 6.73 | 3.47 | -0.294 | 306 |
| 0.9 | 2.24 | 0.0893 | 0.0465 | 5.17 | 5 | 5 | 6.7 | 3.47 | -0.292 | 305 |
| 1 | 2.24 | 0.0893 | 0.0465 | 5.16 | 5 | 5 | 6.7 | 3.47 | -0.292 | 305 |

Reading: the variant behaves very differently from "full". The emitted rate goes to the ceiling (last 10 s: 4.999 to 5.000 = zeta_max at alpha 0.4 and above at 400 s; 4.995 or more from alpha 0.6 at 70 s), C4 collapses to 3.5 to 12 (near the floor at 3.375, not clipped), integration falls to 0.09 for alpha at 0.7 and above, peak falls to 2.2 to 3.5 Hz. At alpha 0.4 and 0.5 (400 s) integration is 0.454 and 0.237 with metastability 0.433 and 0.326. This is not a stable homeostat in v0: the local potential is not what sets the output once coupling is on. Choice 1 (the definition of zeta_pyr) therefore matters a lot, and I cannot tell from the text read which is the paper's intent in a model with long-range input. Unresolved.

## Sweep b: rho (alpha 0.5, beta 0.25, tau 2)

6 seeds, 70 s:

| rho | peak Hz | integr. | metast. | sd mV | rate (post-discard) | rate (last 10 s) | C4 (post-discard) | C4 (last 10 s) | C4 drift %/10 s | settle s |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.94 | 0.989 | 0.00871 | 9.26 | 1.97 | 1.76 | 44.9 | 51.7 | 5.19 | 55.3 |
| 1.5 | 4.96 | 0.989 | 0.00535 | 9.26 | 2.03 | 1.85 | 42.7 | 48.1 | 4.45 | 53.7 |
| 2 | 5.02 | 0.989 | 0.00308 | 9.23 | 2.1 | 1.97 | 40.5 | 44.7 | 3.61 | 51.2 |
| 2.5 | 5.04 | 0.99 | 0.00485 | 9.19 | 2.18 | 2.08 | 38.5 | 41.3 | 2.66 | 46.4 |
| 3 | 5.1 | 0.99 | 0.00326 | 9.14 | 2.26 | 2.18 | 36.4 | 38 | 1.61 | 34.9 |
| 3.5 | 5.15 | 0.99 | 0.0042 | 9.06 | 2.35 | 2.33 | 34.5 | 34.9 | 0.459 | 0 |
| 4 | 5.2 | 0.99 | 0.00381 | 8.96 | 2.47 | 2.52 | 32.6 | 31.9 | -0.816 | 9.09 |

Reference without plasticity (tau 1e12 so C4 stays 33.75, only to record the rate): peak 5.15, integration 0.990, metastability 0.007, rate 2.39.

| (off) | peak Hz | integr. | metast. | sd mV | rate (post-discard) | rate (last 10 s) | C4 (post-discard) | C4 (last 10 s) | C4 drift %/10 s | settle s |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 0.99 | 0.00691 | 9.02 | 2.39 | 2.38 | 33.8 | 33.8 | 0 | 0 |

3 seeds, 400 s:

| rho | peak Hz | integr. | metast. | sd mV | rate (post-discard) | rate (last 10 s) | C4 (post-discard) | C4 (last 10 s) | C4 drift %/10 s | settle s |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.95 | 0.616 | 0.303 | 5.37 | 1.17 | 0.861 | 64.4 | 70 | -0.00339 | 131 |
| 1.5 | 4.98 | 0.812 | 0.21 | 6.51 | 1.36 | 1.09 | 62.1 | 68.7 | 0.0446 | 163 |
| 2 | 4.93 | 0.954 | 0.0593 | 7.9 | 1.54 | 1.22 | 58.8 | 67.9 | 0.00306 | 228 |
| 2.5 | 4.88 | 0.986 | 0.00581 | 9.02 | 1.75 | 1.45 | 52.7 | 63.2 | 0.35 | 306 |
| 3 | 4.7 | 0.989 | 0.00368 | 9.26 | 1.98 | 1.77 | 44.6 | 51.3 | 0.428 | 306 |
| 3.5 | 5.1 | 0.99 | 0.00334 | 9.14 | 2.26 | 2.18 | 36.5 | 38.2 | 0.147 | 170 |
| 4 | 5.25 | 0.978 | 0.027 | 8.48 | 2.76 | 3.1 | 29.4 | 27.1 | -0.253 | 256 |

Clamp check: at 70 s the emitted rate (last 10 s) is 1.76, 1.85, 1.97, 2.08, 2.18, 2.33, 2.52 for rho 1 to 4. At 400 s it is 0.86, 1.09, 1.22, 1.45, 1.77, 2.18, 3.10. It rises with rho (monotone) but not one to one. The emitted rate stays below rho at every rho tested; the gap (rho minus rate, 400 s, last 10 s) is 0.14 at rho 1, 0.41 at 1.5, 0.78 at 2, 1.05 at 2.5, 1.23 at 3, 1.32 at 3.5 and 0.90 at 4. So the ISP does not clamp the mean emitted rate to rho. The reason I can see (not tested separately): the fixed point of the equation is E[zeta_inh (zeta_pyr - rho)] = 0, a rate weighted by the inhibitory rate, not E[zeta_pyr] = rho; the oscillation makes the two differ. No clips happened, so the C4 floor is not what keeps the rate away from rho; whether it would reach rho in a much longer run was not tested. Not tuned.

## Sweep c: tau (alpha 0.5, beta 0.25, rho 2.5)

6 seeds, 70 s:

| tau s | peak Hz | integr. | metast. | sd mV | rate (post-discard) | rate (last 10 s) | C4 (post-discard) | C4 (last 10 s) | C4 drift %/10 s | settle s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 3.92 | 0.976 | 0.0156 | 7.73 | 1.41 | 1.37 | 64.1 | 65.3 | -0.0316 | 18.4 |
| 0.5 | 4.8 | 0.988 | 0.00585 | 9.16 | 1.82 | 1.61 | 49.9 | 57.6 | 4.34 | 53.6 |
| 2 | 5.04 | 0.99 | 0.00485 | 9.19 | 2.18 | 2.08 | 38.5 | 41.3 | 2.66 | 46.4 |
| 10 | 5.15 | 0.99 | 0.00306 | 9.07 | 2.34 | 2.31 | 34.7 | 35.3 | 0.682 | 0 |
| 50 | 5.15 | 0.99 | 0.0035 | 9.04 | 2.38 | 2.37 | 33.9 | 34.1 | 0.144 | 0 |

3 seeds, 400 s:

| tau s | peak Hz | integr. | metast. | sd mV | rate (post-discard) | rate (last 10 s) | C4 (post-discard) | C4 (last 10 s) | C4 drift %/10 s | settle s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 3.9 | 0.974 | 0.0136 | 7.5 | 1.38 | 1.38 | 65.1 | 65.3 | -0.0939 | 18.2 |
| 0.5 | 3.9 | 0.977 | 0.0125 | 7.88 | 1.46 | 1.38 | 62.5 | 65.3 | 0.0148 | 90.4 |
| 2 | 4.88 | 0.986 | 0.00581 | 9.02 | 1.75 | 1.45 | 52.7 | 63.2 | 0.35 | 306 |
| 10 | 5.08 | 0.99 | 0.00311 | 9.2 | 2.18 | 2.01 | 38.7 | 43 | 0.49 | 305 |
| 50 | 5.15 | 0.99 | 0.00325 | 9.08 | 2.34 | 2.3 | 34.8 | 35.7 | 0.134 | 36.6 |

Does the result depend on tau? Yes in the quantities that carry the effect: mean C4 (last 10 s, 400 s) 65.3 / 65.3 / 63.2 / 43.0 / 35.7 for tau 0.1 / 0.5 / 2 / 10 / 50, rate (last 10 s) 1.38 / 1.38 / 1.45 / 2.01 / 2.30, peak 3.9 / 3.9 / 4.9 / 5.1 / 5.15 Hz. Integration stays 0.974 to 0.990 for all tau: no tau at rho 2.5 removes the saturated state. Small tau (0.1, 0.5) puts the peak at 3.9 Hz at 400 s, that is a shift of the rhythm down from 5.15 Hz (off), still not alpha.

Is 70 s enough? **No** for tau 0.5 and 2 s (and 10 s on a slower scale): at 70 s the mean C4 for tau 2 is 41.3 and still rising 2.7 % per 10 s, while at 400 s it is 63.2 (settle time about 306 s for tau 2, 90 s for tau 0.5, 18 s for tau 0.1). At tau 10 and 50 C4 moves little in 70 s (35.3 and 34.1 vs 33.75 initial) and at 400 s tau 10 is at 43.0 with settle about 305 s; tau 50 has not settled in 400 s in any meaningful sense (C4 35.7 vs 33.75; its settle value 36.6 s only means it stayed inside the 5 % band). Consequence: the 70 s sweeps a and b mostly show the transient, not the equilibrium, for the paper-default tau; the 400 s tables are the ones to trust, and even those drift (0.3 to 0.5 % per 10 s at tau 2 and 10).

## What moved, what did not

Moved: mean C4 (last-10 s mean, 400 s: about 70 at rho 1, up to 94 at alpha 1.0); integration at rho at or below 2 (400 s) and at alpha 0.8 to 1.0 (stays high instead of collapsing); metastability at rho 1 to 1.5 (0.30 and 0.21, 400 s) and at alpha 0.9 to 1.0; peak frequency moves a little (3.9 to 5.5 Hz across the ISP-on sweeps), not toward alpha.

Did not move: the saturated working point at the paper defaults (integration 0.986 to 0.990 at alpha 0.5, rho 2.5); the 5 Hz peak; the low-alpha transition at 0.1 to 0.2.

Negative or unresolved: ISP does not clamp the rate to rho; 70 s is too short; the variant without the long-range term is unstable in this model; c4_min and the C4 units are not backed by the text read; the paper's rho/tau were set in another parameter set. The results say nothing about which scenario (typical, acetylcholine, nicotine) is right; scenarios were not touched.

## Not done

- No test at other beta, r0 or with the receptor-density gain (k_receptor stays as in the scenario).
- No sweep of c4_min (hypothesis) or of the C4 units; no run longer than 400 s; tau 50 not run to convergence.
- No statistics beyond the mean over seeds in the tables (the std over seeds is in the json files, not in the tables).
