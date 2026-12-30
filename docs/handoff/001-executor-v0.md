# 001 - Executor v0 (proposal, needs user approval before coding)

Source: `en/00-research-notebook.md`, section "Design decisions (proposed)". Read it and Guides 3 and 5 first.

## Goal
Python package `brain_executor/` that simulates region-level neural mass activity and outputs EEG-like signals, with receptor-modulated parameters and explicit uncertainty.

## Core
1. One Jansen-Rit neural mass per region, network coupled by a structural connectome.
2. Per-region excitatory gain alpha, inhibitory gain beta and sigmoid slope r0, modulated by relative receptor densities (Hansen 2022 atlas, z-scores, relative between regions only, cortex only).
3. Design reference: Coronel-Oliveros 2021 (90-region AAL connectome; alpha, beta, r0 static/tonic). Its numeric parameter values were NOT read by the chat Claude: read the paper (open access, PLoS Comput Biol) and cite exact values and table/equation numbers before coding them.
4. Every parameter = {mean, interval, evidence label, source DOI}. Scenarios (typical, autism, Down, bipolar, borderline, sex/age modulators) are config files, never hardcoded.
5. Outputs: time series, power spectrum, aperiodic slope (comparable output only), simple segregation/integration index.

## Out of scope for v0
Phase 2/3, real data loaders, GUI, teaching layer (separate task 002 after v0 works).

## Open questions for the user (ask before assuming)
- Connectome source: AAL 90 as in the paper, or another atlas matching the Hansen cortical parcellation (100 regions)? Note the mismatch; propose a mapping.
- Python only, or also a JS port for the demo?
- How are sex/age modulators scaled, given only one-receptor studies exist (notebook: Sex and life stages)?

## Definition of done
- Runs a typical-brain scenario, plots spectrum, one test per module, README with how to run.
- `docs/handoff/status.md` updated.
