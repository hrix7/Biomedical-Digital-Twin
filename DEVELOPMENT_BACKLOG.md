# Development backlog

## Completed

- 2026-11-12: Preserve small-timestep inflow contributions with expm1 and reject nonfinite or unrepresentable simulation inputs.

## Completed — 2026-11-13

Ranked calibration grid, runner-up gap and boundary diagnostics.

## Completed — 2026-11-14

Finite calibration-loss contract and overflow-safe RMSE.

## Completed — 2026-11-15

Correct post-step observation timestamps and expose flow intervals.

## Completed — 2026-11-17

Independent forcing-step probe.

## Completed — 2026-11-18

Avoid intermediate flow-product overflow and underflow.

## Completed — 2026-11-19

Validate experiment configuration before simulation.

## Completed — 2026-11-20

Continuous-ramp forcing convergence probe.

## Next priorities

1. Quantify calibration uncertainty without treating the finite grid as a confidence region.
2. Evaluate model mismatch separately from same-model recovery.
3. Extend analytic probes with explicit numerical-domain limits.

## Completed — 2026-11-21

Preserve tiny continuous-ramp response.

## Completed — 2026-11-24

Discrete calibration loss profiles.

## Current ordered next steps

1. Quantify calibration noise sensitivity with a declared conditional resampling protocol before confidence-region claims.
2. Review public-data terms, exact release/checksums and subject mappings before ingestion; keep synthetic and public-data evaluation distinct.

## Completed — 2026-11-25

Calibration observation-bias sensitivity.

## Current next steps

1. Review a conditional noise-resampling protocol and residual assumptions before statistical uncertainty claims.
2. Review real-data license/version/checksums and subject mappings before ingestion.

## Completed — 2026-11-26

Validate discrete profile inputs.

## Current ordered next steps

1. Review a conditional noise-resampling protocol and residual assumptions before statistical uncertainty claims.
2. Review official data terms/version/checksums and subject mapping before any real-data ingestion.


## Completed — 2026-11-28

Calibration residual diagnostics. Calibration-only observed-minus-predicted mean, RMSE and centered lag-1 ratio; stable scaled computation and explicit constant-residual null. This exposes assumptions before resampling; no normality/independence test, confidence interval or holdout fitting.

## Next ordered work

1. Review these conditional diagnostics before expanding experiments; keep descriptive scenarios separate from statistical uncertainty.
2. Review exact public release/terms/checksums and participant mapping before real-data integration.


## Completed — 2026-11-29

Calibration residual segments. Predeclared first/second calibration halves reveal descriptive residual changes without refitting or inspecting holdout observations. Odd extra sample belongs to second half; single-sample calibration has no segments. No stationarity test or resampling authorization.

## Next ordered work

1. Review conditional strata and failure patterns before changing methods; avoid selecting favorable scenarios.
2. Review exact public-data release/terms/checksums/participant mapping before integration.


## Completed — 2026-11-30

Validate direct calibration grid domain. Direct calibration_grid calls now reject duplicate/nonpositive/nonfinite/boolean grids, invalid timesteps and ambiguous observation types before ranking. Configuration validation remains independent; unique positive tuple/list grids are supported.

## Current ordered next work

1. Review numerical-domain and residual/model-mismatch limits before expanding scenarios.
2. Review exact public release/terms/checksums and participant mapping before real-data ingestion.


## Completed — 2026-12-01

Omitted venous pressure mismatch. Separate noiseless predeclared Pv=0/5/10 mmHg generator using C*dP/dt=Q-(P-Pv)/R and fixed initial absolute pressure 80. Fit the original zero-Pv finite grid on calibration only, evaluate untouched forward holdout. Teaching mismatch, not patient estimates or clinical validation; primary RNG unchanged.

## Next ordered work

1. Review these fixed comparisons and model assumptions before expanding methods.
2. Review exact public release/terms/checksums and participant mapping before real-data integration.

## 2026-12-02

RMSE rejects boolean/nonnumeric measurements consistently with calibration residual inputs; scale-safe finite loss retained.

Next: retain predeclared comparisons; verify public release provenance before data integration.

## 2026-12-03

Expose all exactly tied calibration-grid minimizers with deterministic ordering. No near-tie tolerance, confidence region or change to the original selected fit. Primary synthetic generators/seeds unchanged.

Next: review model assumptions and documented public release provenance before integration.

## 2026-12-04

Use exponent-scaled products for ramp and constant-flow contributions before multiplication underflows. Independent decimal/leading-term fixtures preserve tiny but representable pressures. Time/time-constant ratio underflow remains a numerical-domain limitation; no claim of arbitrary-precision simulation.

Next: continue meaningful numerical/model checks and reviewed public-data prerequisites; no parameter/seed churn.

## December 7 — Preserve forcing when dimensionless time underflows

Refactored small-step analytic forcing into dt/C times stable entire-function factors, and added exponent-scaled division without forming an unrepresentable inverse. The step and linear-ramp paths now preserve finite contributions even if time/(R*C) rounds to zero. Degree-four factors on [0,1e-3) retain the zero limit; independent 80-digit Decimal exponential fixtures check interior and switch-adjacent values. Existing primary forcing, calibration split/grid and seeds unchanged. This is finite arithmetic support, not arbitrary-precision/physiological/clinical validation; time constants and final values must still be representable.

Next: continue reviewing numerical domains and suitable paired flow/pressure public-data prerequisites; no arbitrary generator churn.

## December 17 — Calibration grid-boundary diagnostic
Exact minimizer summaries now include sampled R/C bounds, whether any tied minimizer touches each lower/upper bound, and whether all minimizers are interior. This exposes a possible truncated search without adding a tolerance or changing fit selection. Interior status does not establish identifiability, uncertainty or global optimality; bounds describe sampled coordinates, including sparse grids. Independent interior/edge/tied/singleton fixtures added. Existing fits, synthetic data and calibration losses unchanged. Next: review bounded-search/model-mismatch evidence and paired flow/pressure provenance before expanding calibration.
