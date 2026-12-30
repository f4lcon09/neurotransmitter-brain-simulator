# 004 — Experiment A: inhibitory synaptic plasticity (ISP) on the v0 single-rhythm model

Branch: `exp/isp` (from main at 1d2bfa1). Written by the chat Claude. Runs in parallel with 005 (delays). Do not touch 005's branch.

## Question
Does adding ISP to the v0 model (a) remove the saturated working point (integration 0.99 at alpha 0.5, beta 0.25), and (b) give a parameter (rho) that moves the rhythm without changing the coupling? Hypothesis only; nothing here is a finding until measured.

## Source (read depth: open text, passages; equation copied from the Methods text, not from the authors' code)
[Coronel-Oliveros 2026](https://doi.org/10.1371/journal.pcbi.1013463), section 4.4. Per region:

    tau * dC4/dt = zeta_inh(t) * (zeta_pyr(t) - rho) * (C4/C - C4min/C)^beta_b
    zeta_inh = S(C3 * x0);  zeta_pyr = S(x1 - x2)      (S = the sigmoid, same as the model)

Paper defaults (a DIFFERENT parameter set than v0: two subpopulations, A 3.9, B 26.4, a 120, b 60): tau 2 s (explored 0.01 to 50 s, log), rho 2.5 (explored 1 to 4 for the main sims, 2 to 3 for the sleep fit; unit s^-1, same as zeta_max = 5), bounding exponent beta_b = 1, C4 initial 0.25*C, C4min not stated in the text I read: choose and flag it. Euler-Maruyama, 1 ms.
Name clash: the paper's beta_b (bounding exponent) is NOT the model's beta (inhibition scaling). Use `isp_bound` in code.

## Do
1. Add ISP to `model.simulate` as an OPTIONAL argument (default off). With it off, output must be bit-identical to v0 for the same seed (add a test).
2. C4 becomes a per-region state, initialised to v["C4"]. Keep C4 >= C4min and finite; if the update would leave the bound, clip and count how often (report it).
3. In v0 the pyramidal potential includes the long-range term (C*alpha*x3). Use the same potential for zeta_pyr as the paper's x1 - x2 is in a model without that term? Decide, say which, and flag any deviation from the paper's definition in code and in the result file.
4. Experiments (same metrics as `run.METRICS`, which now include `metastability`; 3 seeds, 60 s + 10 s discard first; 6 seeds for the final tables):
   a. alpha sweep (0 to 1, step 0.1) at beta 0.25, with ISP on, rho 2.5, tau 2. Compare with ISP off. Does integration still jump to 0.99?
   b. rho sweep (1.0 to 4.0, step 0.5) at alpha 0.5, beta 0.25: peak_hz, integration, metastability, mean pyramidal rate, mean C4.
   c. tau sweep (0.1, 0.5, 2, 10, 50 s) at rho 2.5: does the result depend on tau? Is 70 s long enough for C4 to settle (report convergence)?
   d. Check the clamp: mean pyramidal rate vs rho. If it does not track rho, say so; do not tune until it does.
5. Do NOT change scenarios' alpha/beta/r0 to make results look better. Do NOT add numbers that are not sourced; every new parameter goes through `params.Param` with value or range, source link and read depth label (rho, tau, isp_bound: "passages"; C4min: "hypothesis").

## Report (`docs/handoff/004-result.md`, English, one table per sweep)
Say plainly what moved and what did not, including negative results. Keep "peak about 5 Hz, not alpha" visible: say whether ISP changes it. Do not claim the model now matches EEG. No diagnosis wording. Do not edit `status.md` (the chat Claude merges it). Commit small on `exp/isp`, push the branch, do not touch main.
