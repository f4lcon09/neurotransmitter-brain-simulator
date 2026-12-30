# 005 — Experiment B: conduction delays on the v0 single-rhythm model

Branch: `exp/delays` (from main at 1d2bfa1). Written by the chat Claude. Runs in parallel with 004 (ISP). Do not touch 004's branch.

## Question
Do inter-regional conduction delays (a) move the peak from about 5 Hz toward alpha (8 to 12 Hz) and (b) make synchrony intermediate and variable instead of saturated (integration 0.99 at alpha 0.5, beta 0.25)? Hypothesis only.

## Source (read depth: abstract only for both; the full text was NOT read)
- [Siebenhuhner 2025 preprint](https://doi.org/10.1101/2025.08.18.670813): best fit in a metastable regime with small delays, realistic lifetimes, intermediate and variable FC.
- [Williams 2023](https://doi.org/10.1016/j.neuroimage.2023.120318): alpha-band (8 to 12 Hz) phase-synchronization networks in MEG; distance-dependent delays were the most probable.
Try to open the full text of at least one (use the open-access routes; say what you could read and at what depth). Report any velocity or delay value only if you saw it in a source, with link and depth.

## Do
1. Add delays to `model.simulate` as an OPTIONAL argument (default off): input to region i is sum_j w_ij * zeta_j(t - d_ij), with d_ij in whole steps. With delays off, output must be bit-identical to v0 for the same seed (add a test). Keep memory bounded (ring buffer).
2. Delay matrix. The repo has NO region distances. Options, in this order: (a) parcel centroid coordinates of Schaefer 100 from an open source (check licence; download by script with pinned commit and SHA-256 like `atlas.py`, never store the files; Euclidean distance as a stand-in for fibre length, flag it); (b) if no usable source opens, run only the uniform-delay control and say that the distance version is blocked.
3. Experiments (same metrics as `run.METRICS`; 3 seeds, 60 s + 10 s discard first; 6 seeds for final tables):
   a. UNIFORM control: same delay for every pair, 0, 2, 5, 10, 15, 20 ms, at alpha 0.5, beta 0.25.
   b. DISTANCE-based (if 2a works): delay = distance / velocity. The velocity is not a known number here: sweep 3 to 4 values, mark them "exploratory, not sourced" unless a source you read gives them, and state the resulting delay range in ms for each.
   c. alpha sweep (0 to 1) at beta 0.25 with the best-looking delay setting vs. no delay. Does integration still jump to 0.99?
4. Do NOT pick the delay that gives 10 Hz and call it the answer: report the whole sweep. Do NOT change scenarios. New parameters go through `params.Param` with source link and read depth label ("hypothesis" for anything unsourced).

## Report (`docs/handoff/005-result.md`, English, one table per sweep)
Say plainly what moved and what did not, including negative results, and runtime per run. Do not claim the model now matches EEG. No diagnosis wording. Do not edit `status.md` (the chat Claude merges it). Commit small on `exp/delays`, push the branch, do not touch main.
