# Synthetic data provenance

Solve the two-element Windkessel equation C dP/dt = Q − P/R with venous pressure set to zero. Flow is max(0, 80 + 70 sin(2 pi t)) mL/s, R is 1.2 mmHg s/mL, C is 1.5 mL/mmHg, initial pressure is 80 mmHg, dt is 0.02 s, and duration is 12 s. Use the exact piecewise-constant-flow update to avoid Euler instability. Add Gaussian pressure noise with SD 1 mmHg. Fit R and C on only the first 300 samples using an explicit 5-by-5 grid; evaluate the remaining 300 samples as a forward forecast, carrying state from the start without assimilating holdout observations. Report error against observations and known synthetic truth, compare a fixed R=1,C=1 baseline, and perturb fitted R by ±20%. This is a simplified synthetic circulation surrogate, not a calibrated human digital twin. Grid resolution, assumed initial pressure, constant parameters and same-model data generation limit conclusions.

All input data are generated locally by the committed `pipeline.py` from `config.json`. No public dataset is downloaded, no patient records are used, and no data license or access credential is required. The included CSV is a reproducible generated artifact, not collected biomedical measurements. `results/manifest.json` records SHA-256 checksums; `results/results.json` records configuration and generator source hashes. Python random.Random uses explicitly listed seeds. Exact bytes are verified within the same environment; floating-point last bits can vary across platforms. Reproduce on Python 3.11, ubuntu-24.04 for CI parity.

Code and generated synthetic artifacts are released under the repository MIT license. Do not add identifiable health data to this repository. A future public-data extension must document dataset version, source URL, terms, checksum, access constraints, subject-level splits and exclusions before running.


November 28 diagnostic extension: Calibration-only observed-minus-predicted mean, RMSE and centered lag-1 ratio; stable scaled computation and explicit constant-residual null. This exposes assumptions before resampling; no normality/independence test, confidence interval or holdout fitting. Existing primary generator, seeds and detector/model settings are unchanged.


November 29 extension: Predeclared first/second calibration halves reveal descriptive residual changes without refitting or inspecting holdout observations. Odd extra sample belongs to second half; single-sample calibration has no segments. No stationarity test or resampling authorization. Primary generator, model/detector settings and seeds unchanged.


November 30 numerical correction: Direct calibration_grid calls now reject duplicate/nonpositive/nonfinite/boolean grids, invalid timesteps and ambiguous observation types before ranking. Configuration validation remains independent; unique positive tuple/list grids are supported. Generator inputs, primary data and predeclared seeds remain unchanged.


December 1 method extension: Separate noiseless predeclared Pv=0/5/10 mmHg generator using C*dP/dt=Q-(P-Pv)/R and fixed initial absolute pressure 80. Fit the original zero-Pv finite grid on calibration only, evaluate untouched forward holdout. Teaching mismatch, not patient estimates or clinical validation; primary RNG unchanged. Primary generated inputs and source seeds unchanged.

## 2026-12-03

Expose all exactly tied calibration-grid minimizers with deterministic ordering. No near-tie tolerance, confidence region or change to the original selected fit. Primary synthetic generators/seeds unchanged.

Next: review model assumptions and documented public release provenance before integration.

December 4: Tiny ramp/constant-flow contributions use scaled products before intermediate underflow. This improves finite arithmetic, not physical/clinical validity. Extremely small time/tau ratios that themselves underflow remain unsupported.

## December 7 — Preserve forcing when dimensionless time underflows

Refactored small-step analytic forcing into dt/C times stable entire-function factors, and added exponent-scaled division without forming an unrepresentable inverse. The step and linear-ramp paths now preserve finite contributions even if time/(R*C) rounds to zero. Degree-four factors on [0,1e-3) retain the zero limit; independent 80-digit Decimal exponential fixtures check interior and switch-adjacent values. Existing primary forcing, calibration split/grid and seeds unchanged. This is finite arithmetic support, not arbitrary-precision/physiological/clinical validation; time constants and final values must still be representable.

Next: continue reviewing numerical domains and suitable paired flow/pressure public-data prerequisites; no arbitrary generator churn.
