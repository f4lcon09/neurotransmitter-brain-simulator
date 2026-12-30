# 005 result: conduction delays on the v0 single-rhythm model

Branch `exp/delays`. Everything below was computed by `python -m brain_executor.delay_experiment` (code in the branch, JSON in the git-ignored `output/`). Setting: Schaefer 100 connectome (Hansen 2022), scenario `typical`, dt = 1 ms, 60 s kept after 10 s discarded, **6 seeds** for every row (mean ± SD over seeds; I did not run a separate 3-seed exploration), same metrics as `run.METRICS`. Peak resolution is 0.05 Hz (20 s windows). Fixed: alpha = 0.5, beta = 0.25 unless stated. Not a claim that the model matches EEG; no clinical meaning.

## What was built
- `model.simulate(..., delays=None)`: optional delays in whole steps, scalar or (n, n) matrix, input to region i = sum_j w_ij zeta_j(t - d_ij), ring buffer of max(d)+1 steps (bounded memory). History before t = 0 is zero firing (transient discarded). With `delays=None` the original code path runs: test pins the SHA-256 of the v0 output (v0 = commit 1d2bfa1) for a 6-region ring, batch of 2 alphas. `delays=0` and an all-zero matrix agree with no delay to 1e-9 (not bit-identical, different summation path; the "0 ms" rows below use that path).
- `atlas.distances()`: Euclidean distance (mm) between Schaefer 100 (7 networks) parcel centroids, from the CBIG repository (ThomasYeoLab/CBIG, commit 10858c07, MIT licence checked in its LICENSE.md), downloaded by `python -m brain_executor fetch` with pinned commit and SHA-256, never committed. Euclidean distance is a stand-in for fibre length (flag: real fibres are longer and curved, so delays here are lower bounds for a given velocity). Row order was not documented in a file I could check against the connectome; indirect check: distance correlates negatively with log connection weight (r = -0.60 over connected pairs) and homotopic pairs (i, i+50) have mean weight 0.227 vs 0.127 for all pairs.
- Parameters in `delay_experiment.DELAY_PARAMS` go through `params.Param`. They are not added to the scenario JSON, so scenarios are unchanged.

## Sources and read depth
- Siebenhuhner 2025 preprint (https://doi.org/10.1101/2025.08.18.670813): main text, methods and captions read through a page-summarising tool (references, supporting information and equation images not available): depth **passages**. Stuart-Landau oscillators on 100 Schaefer parcels, not Jansen-Rit. Delays come from the HCP fibre-length matrix; the text gives mean delays of 3 or 5 ms in figures; no velocity in m/s in the text I saw; the distance-to-delay equation was an image I could not read. Statement seen: with smaller delays lifetimes were unrealistically long, with larger delays too short.
- Williams 2023 (https://doi.org/10.1016/j.neuroimage.2023.120318), read as the open-access Aalto copy, characters 0 to 100000 of 146127: depth **passages**. Wilson-Cowan oscillators, 148 Destrieux regions, MEG. Distance-dependent delays = Euclidean centroid distance in MNI space divided by one uniform velocity (this is what I copied). Velocity PRIOR 8 ± 2 m/s (Sec. 2.2.5; the paper says literature central values lie 1.1 to 7.4 m/s). Isochronous delay prior 10 ± 3 ms, posterior mean 9.5 ms. Distance-dependent model most probable (0.54 vs 0.32 mixed vs 0.14 isochronous at one threshold). I did not see the velocity posterior.
- Only 8 m/s has a source (a prior, not an estimate). 2, 4, 9, 10, 12, 16 m/s are exploratory, not sourced.

## Sweep a: uniform delay (alpha 0.5, beta 0.25)
| uniform delay | peak Hz | sd mV | slope | integration | metastability | segregation | s/run |
|---|---|---|---|---|---|---|---|
| 0 ms | 5.15 ± 0.00 | 9.02 ± 0.01 | -1.71 ± 0.01 | 0.99 ± 0.00 | 0.01 ± 0.00 | 0.00 ± 0.00 | 7 |
| 2 ms | 5.15 ± 0.00 | 8.58 ± 0.01 | -1.75 ± 0.01 | 0.99 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 7 |
| 3 ms | 5.15 ± 0.00 | 8.35 ± 0.01 | -1.78 ± 0.01 | 0.98 ± 0.00 | 0.01 ± 0.00 | 0.00 ± 0.00 | 6 |
| 4 ms | 5.18 ± 0.03 | 8.11 ± 0.03 | -1.82 ± 0.02 | 0.98 ± 0.00 | 0.02 ± 0.01 | 0.00 ± 0.00 | 3 |
| 5 ms | 5.20 ± 0.00 | 7.87 ± 0.03 | -1.86 ± 0.02 | 0.98 ± 0.00 | 0.02 ± 0.01 | 0.00 ± 0.00 | 7 |
| 6 ms | 5.24 ± 0.02 | 7.59 ± 0.02 | -1.92 ± 0.02 | 0.97 ± 0.01 | 0.03 ± 0.01 | 0.00 ± 0.00 | 3 |
| 7 ms | 5.29 ± 0.04 | 7.26 ± 0.03 | -2.00 ± 0.02 | 0.96 ± 0.00 | 0.03 ± 0.01 | 0.00 ± 0.00 | 3 |
| 8 ms | 8.25 ± 0.00 | 6.20 ± 0.08 | -1.66 ± 0.18 | 0.10 ± 0.06 | 0.14 ± 0.10 | 0.04 ± 0.00 | 3 |
| 9 ms | 8.25 ± 0.00 | 6.13 ± 0.01 | -1.48 ± 0.00 | 0.03 ± 0.00 | 0.02 ± 0.00 | 0.04 ± 0.00 | 3 |
| 10 ms | 8.25 ± 0.00 | 6.16 ± 0.01 | -1.48 ± 0.01 | 0.03 ± 0.00 | 0.02 ± 0.00 | 0.04 ± 0.00 | 7 |
| 15 ms | 8.25 ± 0.00 | 6.42 ± 0.02 | -1.48 ± 0.01 | 0.03 ± 0.00 | 0.01 ± 0.00 | 0.06 ± 0.01 | 7 |
| 20 ms | 8.18 ± 0.03 | 6.74 ± 0.02 | -1.47 ± 0.01 | 0.02 ± 0.00 | 0.01 ± 0.00 | 0.07 ± 0.01 | 9 |

Peak moves from about 5.2 Hz to 8.25 Hz, but as a switch between 7 and 8 ms, not gradually. At the same switch integration drops from 0.96 to about 0.03 (8 ms: 0.10 ± 0.06, seed dependent). Below the switch the model is as saturated as v0 (0.96 to 0.99). Above it the network is desynchronised (random phases of 100 regions give an order parameter of roughly 0.1 by chance, so 0.03 is at the floor). Intermediate synchrony appeared only at 8 ms and only with large seed spread. The switch happens in this model at alpha = 0.5 for 8 ms; I did not test why and have no mechanism claim.

## Sweep b: distance-based delay = Euclidean distance / velocity (alpha 0.5, beta 0.25)
Delay range per velocity (all parcel pairs, before rounding to whole ms; connected pairs in brackets are those with weight > 0), computed by `describe_distance()`:

| velocity | min / median / max, ms | connection-weighted mean, ms |
|---|---|---|
| 2 m/s | 4.5 / 40.7 / 81.8 (4.5 / 27.4 / 77.1) | 26.3 |
| 4 m/s | 2.3 / 20.4 / 40.9 (2.3 / 13.7 / 38.6) | 13.1 |
| 8 m/s | 1.1 / 10.2 / 20.5 (1.1 / 6.9 / 19.3) | 6.6 |
| 16 m/s | 0.57 / 5.1 / 10.2 (0.57 / 3.4 / 9.6) | 3.3 |

(9, 10 and 12 m/s were added to locate the switch; not tabulated for ms.)

| velocity | peak Hz | sd mV | slope | integration | metastability | segregation | s/run |
|---|---|---|---|---|---|---|---|
| 2 m/s | 8.02 ± 0.03 | 6.71 ± 0.03 | -1.44 ± 0.01 | 0.03 ± 0.00 | 0.02 ± 0.00 | 0.07 ± 0.01 | 13 |
| 4 m/s | 8.12 ± 0.03 | 6.44 ± 0.02 | -1.46 ± 0.00 | 0.03 ± 0.00 | 0.01 ± 0.00 | 0.06 ± 0.01 | 8 |
| 8 m/s | 8.19 ± 0.02 | 6.13 ± 0.01 | -1.48 ± 0.01 | 0.03 ± 0.00 | 0.02 ± 0.00 | 0.04 ± 0.00 | 14 |
| 9 m/s | 8.17 ± 0.03 | 6.37 ± 0.18 | -1.80 ± 0.23 | 0.18 ± 0.11 | 0.24 ± 0.12 | 0.04 ± 0.00 | 17 |
| 10 m/s | 6.23 ± 1.47 | 7.03 ± 0.59 | -1.93 ± 0.17 | 0.59 ± 0.38 | 0.19 ± 0.16 | 0.02 ± 0.02 | 17 |
| 12 m/s | 5.22 ± 0.03 | 7.90 ± 0.03 | -1.91 ± 0.03 | 0.95 ± 0.02 | 0.05 ± 0.02 | 0.01 ± 0.00 | 17 |
| 16 m/s | 5.20 ± 0.00 | 8.25 ± 0.02 | -1.81 ± 0.02 | 0.97 ± 0.01 | 0.02 ± 0.01 | 0.00 ± 0.00 | 22 |

Same story as sweep a: slow velocity (long delays) gives peak 8.0 to 8.2 Hz and integration 0.03; fast velocity (short delays) gives 5.2 Hz and 0.95 to 0.97. The switch sits at about 9 to 10 m/s, i.e. a connection-weighted mean delay of about 5.3 to 5.8 ms (6.57 ms x 8/v, before rounding), lower than the uniform switch at 7 to 8 ms, so the mean delay alone does not set the switch. Per seed at 10 m/s: integration 0.27, 0.94, 0.40, 0.10, 0.93, 0.91 and peak 8.1, 5.35, 5.3, 8.15, 5.25, 5.25 Hz: the two states coexist across seeds. At 9 m/s all six seeds are desynchronised-to-intermediate (0.05 to 0.33). Only in this narrow band (9 to 10 m/s) was integration intermediate and metastability higher (0.19 to 0.24 vs 0.01 to 0.05 elsewhere). The sourced prior 8 m/s lies on the desynchronised side, at 8.19 Hz, integration 0.03.

## Sweep c: alpha sweep at beta 0.25, no delay vs uniform 10 ms vs distance 8 m/s
I did not pick a "best" delay by hand to hit 10 Hz: the two settings are the isochronous prior mean of Williams (10 ms; hypothesis here) and their velocity prior (8 m/s). Batch of 11 alphas per run; the runtime is per batch.

No delay (about 25 s per batch)
| alpha | peak Hz | sd mV | integration | metastability | segregation |
|---|---|---|---|---|---|
| 0.0 | 5.52 ± 0.06 | 1.78 ± 0.01 | 0.09 ± 0.00 | 0.05 ± 0.00 | 0.03 ± 0.00 |
| 0.1 | 5.48 ± 0.03 | 2.96 ± 0.02 | 0.13 ± 0.00 | 0.07 ± 0.00 | 0.03 ± 0.00 |
| 0.2 | 4.80 ± 0.00 | 6.05 ± 0.01 | 0.92 ± 0.00 | 0.02 ± 0.00 | 0.00 ± 0.00 |
| 0.3 | 5.00 ± 0.00 | 7.44 ± 0.01 | 0.97 ± 0.00 | 0.01 ± 0.00 | 0.00 ± 0.00 |
| 0.4 | 5.12 ± 0.03 | 8.33 ± 0.01 | 0.98 ± 0.00 | 0.01 ± 0.00 | 0.00 ± 0.00 |
| 0.5 | 5.15 ± 0.00 | 9.02 ± 0.01 | 0.99 ± 0.00 | 0.01 ± 0.00 | 0.00 ± 0.00 |
| 0.6 | 5.15 ± 0.00 | 9.45 ± 0.00 | 0.99 ± 0.00 | 0.01 ± 0.00 | 0.00 ± 0.00 |
| 0.7 | 5.78 ± 0.03 | 6.33 ± 0.11 | 0.95 ± 0.00 | 0.02 ± 0.00 | 0.01 ± 0.01 |
| 0.8 | 8.56 ± 0.09 | 1.29 ± 0.00 | 0.10 ± 0.00 | 0.05 ± 0.00 | 0.03 ± 0.00 |
| 0.9 | 5.70 ± 0.23 | 1.13 ± 0.00 | 0.09 ± 0.00 | 0.05 ± 0.00 | 0.03 ± 0.00 |
| 1.0 | 3.20 ± 0.12 | 1.14 ± 0.00 | 0.09 ± 0.00 | 0.05 ± 0.00 | 0.03 ± 0.00 |

Uniform 10 ms (about 26 s per batch)
| alpha | peak Hz | sd mV | integration | metastability | segregation |
|---|---|---|---|---|---|
| 0.0 | 5.52 ± 0.06 | 1.78 ± 0.01 | 0.09 ± 0.00 | 0.05 ± 0.00 | 0.03 ± 0.00 |
| 0.1 | 5.53 ± 0.03 | 2.94 ± 0.02 | 0.10 ± 0.00 | 0.05 ± 0.00 | 0.03 ± 0.00 |
| 0.2 | 6.05 ± 0.00 | 5.24 ± 0.01 | 0.10 ± 0.01 | 0.05 ± 0.01 | 0.03 ± 0.00 |
| 0.3 | 6.77 ± 0.03 | 6.21 ± 0.01 | 0.06 ± 0.00 | 0.03 ± 0.00 | 0.03 ± 0.00 |
| 0.4 | 7.55 ± 0.00 | 6.42 ± 0.01 | 0.04 ± 0.00 | 0.02 ± 0.00 | 0.04 ± 0.01 |
| 0.5 | 8.25 ± 0.00 | 6.16 ± 0.01 | 0.03 ± 0.00 | 0.02 ± 0.00 | 0.04 ± 0.00 |
| 0.6 | 9.08 ± 0.02 | 5.20 ± 0.02 | 0.03 ± 0.00 | 0.01 ± 0.00 | 0.06 ± 0.00 |
| 0.7 | 10.11 ± 0.04 | 2.27 ± 0.01 | 0.05 ± 0.00 | 0.03 ± 0.00 | 0.03 ± 0.00 |
| 0.8 | 8.68 ± 0.12 | 1.29 ± 0.00 | 0.08 ± 0.00 | 0.04 ± 0.00 | 0.03 ± 0.00 |
| 0.9 | 5.78 ± 0.17 | 1.13 ± 0.00 | 0.09 ± 0.00 | 0.05 ± 0.00 | 0.03 ± 0.00 |
| 1.0 | 3.20 ± 0.12 | 1.14 ± 0.00 | 0.09 ± 0.00 | 0.05 ± 0.00 | 0.03 ± 0.00 |

Distance, 8 m/s (about 60 s per batch)
| alpha | peak Hz | sd mV | integration | metastability | segregation |
|---|---|---|---|---|---|
| 0.0 | 5.52 ± 0.06 | 1.78 ± 0.01 | 0.09 ± 0.00 | 0.05 ± 0.00 | 0.03 ± 0.00 |
| 0.1 | 5.52 ± 0.03 | 2.95 ± 0.02 | 0.11 ± 0.00 | 0.05 ± 0.00 | 0.03 ± 0.00 |
| 0.2 | 5.94 ± 0.02 | 5.25 ± 0.02 | 0.22 ± 0.02 | 0.11 ± 0.01 | 0.05 ± 0.01 |
| 0.3 | 4.95 ± 0.00 | 6.43 ± 0.01 | 0.94 ± 0.00 | 0.02 ± 0.00 | 0.00 ± 0.00 |
| 0.4 | 5.10 ± 0.00 | 7.07 ± 0.03 | 0.95 ± 0.04 | 0.06 ± 0.09 | 0.00 ± 0.00 |
| 0.5 | 8.19 ± 0.02 | 6.13 ± 0.01 | 0.04 ± 0.00 | 0.02 ± 0.00 | 0.04 ± 0.00 |
| 0.6 | 9.00 ± 0.00 | 5.09 ± 0.01 | 0.04 ± 0.00 | 0.02 ± 0.00 | 0.04 ± 0.00 |
| 0.7 | 9.92 ± 0.04 | 2.28 ± 0.01 | 0.06 ± 0.00 | 0.03 ± 0.00 | 0.03 ± 0.00 |
| 0.8 | 8.67 ± 0.10 | 1.29 ± 0.00 | 0.08 ± 0.00 | 0.04 ± 0.00 | 0.03 ± 0.00 |
| 0.9 | 5.74 ± 0.16 | 1.13 ± 0.00 | 0.09 ± 0.00 | 0.05 ± 0.00 | 0.03 ± 0.00 |
| 1.0 | 3.20 ± 0.12 | 1.14 ± 0.00 | 0.09 ± 0.00 | 0.05 ± 0.00 | 0.03 ± 0.00 |
9 m/s integration per seed [0.08, 0.26, 0.18, 0.33, 0.05, 0.15] peak [8.15, 8.15, 8.2, 8.15, 8.2, 8.15]
10 m/s integration per seed [0.27, 0.94, 0.4, 0.1, 0.93, 0.91] peak [8.1, 5.35, 5.3, 8.15, 5.25, 5.25]

Results: without delay integration jumps from 0.13 (alpha 0.1) to 0.92 (alpha 0.2) and stays 0.95 to 0.99 up to alpha 0.7, as in v0. With uniform 10 ms it never jumps: integration stays at or below 0.10 for all alphas, and the peak rises smoothly with alpha from 5.5 Hz (alpha 0.1) to 10.1 Hz (alpha 0.7), then falls (8.7, 5.8, 3.2 Hz for alpha 0.8 to 1.0, where amplitude is small, sd about 1.1 to 1.3 mV, same as without delay). With distance 8 m/s integration is high (0.94 to 0.95) at alpha 0.3 to 0.4 and collapses from alpha 0.5; alpha 0.2 gives 0.22 ± 0.02 with metastability 0.11. So the delays shift the transition rather than removing it: the 0.99 plateau is replaced by either a desynchronised state or a plateau of 0.94 to 0.95 depending on alpha and delay.

## Answer to the question (hypothesis only, not validated)
(a) Peak: yes, in the desynchronised regime the peak sits at 8 to 10 Hz (8.25 Hz at alpha 0.5, up to 10.1 Hz at alpha 0.7 with 10 ms), but it arrives together with the collapse of synchrony, not as a separate effect. (b) Intermediate and variable synchrony: mostly no. Synchrony is either saturated (0.95 to 0.99) or at or below the chance level (0.02 to 0.10; chance for 100 independent phases is ~0.09, see 007); intermediate values occur only in narrow bands near the switch (uniform 8 ms; velocity 9 to 10 m/s; alpha 0.2 with 8 m/s) and are seed dependent. Not found: a delay setting that gives alpha-band peak together with high but not saturated integration.

## Negative results, what failed, what could not be done
- Segregation stays at or below 0.07 everywhere; nothing resembling modular structure.
- Delays were whole milliseconds (dt = 1 ms); the smallest distances (about 0.6 to 1 ms) round to 1 or 0 steps. A smaller dt was not tested.
- Euclidean distance, not fibre length; delay heterogeneity (rather than mean delay) was not separated from the mean. A control with the same delay distribution randomly shuffled over pairs was not run.
- No source gave a velocity or delay for this specific model; Siebenhuhner's equation and parameters were not readable. Neither paper was read in full.
- Peak SD of 0.00 means all seeds fell in the same 0.05 Hz bin, not that the value is exact.
- Seconds per run (2 processes on 2 cores, so slightly slower than alone): uniform 3 to 9 s, distance 8 to 22 s for 70 s of simulated time; alpha batches of 11 runs 25 s (none), 26 s (uniform), 60 s (distance).
