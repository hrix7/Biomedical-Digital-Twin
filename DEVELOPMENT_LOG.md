# Development log

## 2026-11-12 — correctness and reproducibility

Replaced the cancellation-prone 1-exp(-dt/tau) inflow weight with -expm1(-dt/tau). Reject nonfinite simulation inputs and unrepresentable time constants.

Analytic small-step regressions confirm nonzero flow at dt=1e-18 and accumulated flow over 100 steps. Tests reject NaN/infinity and time-constant overflow/underflow while preserving existing analytic and calibration checks.

Validation before publication (Python 3.11.0, macOS):

- Full suite: 12 tests passed with `python3 -m unittest discover -s tests -v`.
- `python3 pipeline.py` regenerated the checked-in data, measured results, report and manifest.
- `python3 pipeline.py --verify` passed independent byte-for-byte recomputation.
- `git diff --check` and actionlint 1.7.12 passed; workflow configuration is unchanged. Optional shellcheck integration is unavailable locally.

Metrics were regenerated, not edited by hand. Source hashes and artifact checksums were refreshed. Linux may differ from macOS in final floating-point bits; CI generates and verifies results within its own runtime. Synthetic data only; no clinical validation is claimed.

Hosted results are available on this repository's [Actions page](https://github.com/hrix7/Biomedical-Digital-Twin/actions). This entry records local checks, not a claim that an as-yet-unobserved hosted run succeeded.

## 2026-11-13

Ranked calibration loss grid, runner-up gap and boundary flags.

Exports all calibration-only R/C losses with a runner-up loss gap and flags indicating whether the best grid value is on an edge. These are finite-grid diagnostics, not confidence regions or a proof of identifiable parameters. A constant equilibrium test demonstrates that different compliances can be indistinguishable up to floating-point roundoff. Holdout data never select grid parameters.

Validation: full unittest suite, pipeline regeneration and byte-for-byte verifier, diff review; GitHub validation outcome is tracked after push. No workflow/permission changes.

## 2026-11-14

Finite calibration-loss contract and overflow-safe RMSE.

Rejects nonfinite or incomplete calibration observations before grid ranking and empty parameter grids before selection. RMSE scales finite differences before squaring so large representable errors do not overflow; unrepresentable differences fail explicitly. Existing calibration and holdout protocol remains unchanged.

Validation before publication: full unittest suite, regenerated pipeline artifacts, byte-for-byte verification and diff review. Workflow configuration/permissions unchanged; existing policy tests pass. Hosted CI is followed after the tested source is published.

## 2026-11-15

Correct post-step observation timestamps and expose flow intervals.

The exact simulator returns pressure after each integration step. time_seconds now correctly labels (i+1)*dt rather than i*dt; flow_interval_start_seconds identifies the start of the preceding piecewise-constant-flow interval. Initial pressure at t=0 is not an exported observation. Pressure values, model parameters and calibration/holdout membership are unchanged; this fixes a one-step time-label error, not a performance gain.

Validation before publication: full unittest suite, pipeline regeneration/byte verifier, diff review and existing workflow-policy tests. Workflows and permissions unchanged. Hosted validation is followed after publication.

## 2026-11-17 — Independent forcing-step probe

Completed the retained, unpublished implementation from November 16. Added a zero-to-constant inflow probe and an independently evaluated two-phase closed form. Every post-step pressure is exported with its analytic reference; tests cover the phase boundary, endpoint, invalid phase sizes and unrepresentable duration. This same-model numerical check is not physiological validation. Full unit tests, pipeline regeneration and artifact verification run before publication; no workflow or permission changes.

## 2026-11-18 — Avoid intermediate flow-product overflow and underflow

The exact update now evaluates R*Q*gain with exponent-scaled multiplication. Valid finite contributions survive intermediate overflow or underflow; truly unrepresentable outputs still fail. Independent extreme-magnitude tests cover both paths, signed/zero products and invalid factors. The idealized model and inference scope are unchanged. Full suite: 24 tests passed; pipeline generation, independent --verify and diff checks passed before publication. No workflow/permission changes; workflow policy tests passed.

## 2026-11-19 — Validate experiment configuration before simulation

Added validation for a nonempty calibration/forward holdout, integer counts/seed, positive finite parameters/timestep, nonnegative noise, unique nonempty parameter grids and representable time constants/durations. Invalid settings fail before simulation. Tests use a simulation spy and exercise the smallest valid record and singleton calibration grid. No clinical validity or confidence-region interpretation is implied. Full suite: 26 tests passed; pipeline generation, independent --verify and diff checks passed before publication. No workflow or permission changes; workflow policy tests passed.

## 2026-11-20 — Continuous-ramp forcing convergence probe

Added an independent continuous-linear-inflow closed form and measured endpoint errors for left-endpoint piecewise-constant simulations at 25/50/100 steps over 2 s. Tests verify initial/decay limits, a separately rearranged analytic formula and observed first-order refinement. This is simplified same-model numerical validation, not physiological or clinical validation. Full suite: 29 tests passed; pipeline generation, independent --verify and diff checks passed before publication. Workflow policy tests passed without workflow/permission changes.

## 2026-11-21 — Preserve tiny continuous-ramp response

Replace cancellation-prone time minus tau times gain with a small-argument series below t/tau=0.001. Compare against a 70-digit Decimal analytic integral from 1e-12 through both sides of the switch, without relaxing existing convergence tests. Same-model numerical check, not physiological validation.

Validation: full existing suite plus new tests (30 passed), pipeline generation and independent --verify, scoped diff review and git diff --check before publication. Hosted CI is followed after pushing. Existing read-only validation/publisher workflows unchanged; workflow-policy tests included.

## 2026-11-24 — Discrete calibration loss profiles

For each R and C grid value, report the minimum calibration RMSE over the other grid parameter. Preserve ties and grid limitations. Hand-grid and permutation/singleton tests independently verify minima. These are discrete nuisance-parameter loss summaries, not confidence intervals or proof of continuous identifiability. No holdout observations enter calibration.

Validation before publication: 32 full-suite tests passed, pipeline regeneration and independent --verify passed, scoped diff/checksum review and git diff --check passed. Workflow policy tests included; workflows and permissions unchanged. Hosted validation followed after pushing.

## 2026-11-25 — Calibration observation-bias sensitivity

Refit the same finite grid after additive -1, 0 and +1 mmHg offsets on calibration observations only. Report selected parameters/loss for each offset. Independent hand-grid and invalid-observation tests verify behavior. This is deterministic systematic-bias sensitivity, not a bootstrap confidence region, sensor validation or patient uncertainty.

Pre-publication validation: 34 full-suite tests passed; pipeline generation and independent --verify, scoped diff and checksum review, git diff --check passed. Existing workflow policy tests included; no permission/workflow changes. Hosted CI followed after publication.

## 2026-11-26 — Validate discrete profile inputs

Require a nonempty finite loss/R/C grid, nonnegative loss, positive parameters and unique parameter pairs before forming loss profiles. Reject NaN/Infinity, invalid shapes and ambiguous duplicate pairs. Hand-grid and zero-loss/permutation cases retain valid behavior. No confidence-region or clinical claim.

Pre-publication: 36 full-suite tests passed, regeneration and independent --verify, scoped diff/checksum review and git diff --check passed. Workflow policy tests included; no permission/workflow changes. Hosted validation followed after push.


## 2026-11-28 — Calibration residual diagnostics

Calibration-only observed-minus-predicted mean, RMSE and centered lag-1 ratio; stable scaled computation and explicit constant-residual null. This exposes assumptions before resampling; no normality/independence test, confidence interval or holdout fitting. Added independent boundary/oracle tests. Full-suite and regenerated artifact checks are required before publication; actual counts and hosted checks are reported in the portfolio development log.

Pre-push evidence: 39 full-suite tests passed; pipeline generation and independent --verify passed; git diff --check passed. Generated primary data bytes remain unchanged. No clinical or population validation.


## 2026-11-29 — Calibration residual segments

Predeclared first/second calibration halves reveal descriptive residual changes without refitting or inspecting holdout observations. Odd extra sample belongs to second half; single-sample calibration has no segments. No stationarity test or resampling authorization. Independent boundary/oracle tests added. Actual full-suite/artifact validation recorded below before publication.

Pre-push evidence: 41 full-suite tests passed, pipeline generation and independent --verify passed, git diff --check passed. Primary generated data bytes unchanged; platform floating-point differences in diagnostics remain distinct from source changes.


## 2026-11-30 — Validate direct calibration grid domain

Direct calibration_grid calls now reject duplicate/nonpositive/nonfinite/boolean grids, invalid timesteps and ambiguous observation types before ranking. Configuration validation remains independent; unique positive tuple/list grids are supported. Independent analytic/boundary tests added. Full-suite and artifact validation recorded before publication.

Pre-push validation: 44 full tests passed; pipeline generation and independent --verify passed; git diff --check passed. Primary generated data bytes unchanged.


## 2026-12-01 — Omitted venous pressure mismatch

Separate noiseless predeclared Pv=0/5/10 mmHg generator using C*dP/dt=Q-(P-Pv)/R and fixed initial absolute pressure 80. Fit the original zero-Pv finite grid on calibration only, evaluate untouched forward holdout. Teaching mismatch, not patient estimates or clinical validation; primary RNG unchanged. Independent analytic/oracle and boundary tests added. Full-suite/artifact evidence recorded before publication.

Pre-push evidence: 45 full-suite tests passed, pipeline generation and independent --verify passed, git diff --check passed. Primary generated input bytes unchanged.

## 2026-12-02

RMSE rejects boolean/nonnumeric measurements consistently with calibration residual inputs; scale-safe finite loss retained.

Next: retain predeclared comparisons; verify public release provenance before data integration.

Validation: 46 full-suite tests passed before publication; pipeline generation and independent --verify passed. Scoped diff and whitespace checks passed. Workflows unchanged; existing workflow policy tests passed. No real patient data, holdout tuning or clinical claims.

## 2026-12-03

Expose all exactly tied calibration-grid minimizers with deterministic ordering. No near-tie tolerance, confidence region or change to the original selected fit. Primary synthetic generators/seeds unchanged.

Next: review model assumptions and documented public release provenance before integration.

Validation: 47 full-suite tests passed before publication. Generated artifacts and independent pipeline --verify matched; new analytic regression fixture passed. Scoped diff/whitespace checks and existing workflow policy tests passed. Workflows, action pins and permissions unchanged. No patient data, paid resources, tuning on holdout data or clinical validation claim.

## 2026-12-04

Use exponent-scaled products for ramp and constant-flow contributions before multiplication underflows. Independent decimal/leading-term fixtures preserve tiny but representable pressures. Time/time-constant ratio underflow remains a numerical-domain limitation; no claim of arbitrary-precision simulation.

Next: continue meaningful numerical/model checks and reviewed public-data prerequisites; no parameter/seed churn.

Validation: 49 full tests passed, including the new independent regression fixture(s). Pipeline generation and independent --verify passed before publication. Scoped source/test diff and whitespace checks passed; existing workflow policy tests passed. Workflows/pins/permissions unchanged. No seeds, scientific acceptance criteria, primary data or holdout sets changed; no clinical claim.

## December 7 — Preserve forcing when dimensionless time underflows

Refactored small-step analytic forcing into dt/C times stable entire-function factors, and added exponent-scaled division without forming an unrepresentable inverse. The step and linear-ramp paths now preserve finite contributions even if time/(R*C) rounds to zero. Degree-four factors on [0,1e-3) retain the zero limit; independent 80-digit Decimal exponential fixtures check interior and switch-adjacent values. Existing primary forcing, calibration split/grid and seeds unchanged. This is finite arithmetic support, not arbitrary-precision/physiological/clinical validation; time constants and final values must still be representable.

Next: continue reviewing numerical domains and suitable paired flow/pressure public-data prerequisites; no arbitrary generator churn.

Validation: 52 full unittest tests passed, including dimensionless-underflow, scaled-division and independent 80-digit Decimal fixtures. Generated artifacts and independent --verify passed; diff/whitespace review passed. Workflows/pins/permissions unchanged and existing policy tests passed. Primary seeds/data/calibration split unchanged.

## December 17 — Calibration grid-boundary diagnostic
Exact minimizer summaries now include sampled R/C bounds, whether any tied minimizer touches each lower/upper bound, and whether all minimizers are interior. This exposes a possible truncated search without adding a tolerance or changing fit selection. Interior status does not establish identifiability, uncertainty or global optimality; bounds describe sampled coordinates, including sparse grids. Independent interior/edge/tied/singleton fixtures added. Existing fits, synthetic data and calibration losses unchanged. Next: review bounded-search/model-mismatch evidence and paired flow/pressure provenance before expanding calibration.

Validation: 56 full unit tests passed; pipeline generation and deterministic checksum verification passed. Compared prior/current JSON: synthetic data hash, selected fit, every other metric and exact minimizer pairs unchanged. Existing selected-fit boundary flag preserved; new summary covers every exact tie.
