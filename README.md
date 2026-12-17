# Biomedical-Digital-Twin

Synthetic two-element Windkessel parameter estimation. Reproducible educational biomedical engineering project, with daily verified experiment reports.

**Synthetic data only. No clinical validity, diagnostic performance or medical-device suitability is claimed.** Every metric in [the report](results/report.md) is computed by the pipeline. There are no hand-entered performance claims.

## Run locally

Requires Python 3.11 and Git. No packages, credentials, network access, special hardware or downloaded datasets are required.

```sh
python3 -m unittest discover -s tests -v
python3 pipeline.py
python3 pipeline.py --verify
```

Run commands from this repository's root. `--output /tmp/experiment` supports isolated results. `--verify` recomputes data and metrics and compares every artifact byte and manifest; it exits nonzero on missing or modified results. To change an experiment, edit `config.json`, run tests, regenerate, verify and review the diff before committing.

## Method and provenance

Solve the two-element Windkessel equation C dP/dt = Q − P/R with venous pressure set to zero. Flow is max(0, 80 + 70 sin(2 pi t)) mL/s, R is 1.2 mmHg s/mL, C is 1.5 mL/mmHg, initial pressure is 80 mmHg, dt is 0.02 s, and duration is 12 s. Use the exact piecewise-constant-flow update to avoid Euler instability. Add Gaussian pressure noise with SD 1 mmHg. Fit R and C on only the first 300 samples using an explicit 5-by-5 grid; evaluate the remaining 300 samples as a forward forecast, carrying state from the start without assimilating holdout observations. Report error against observations and known synthetic truth, compare a fixed R=1,C=1 baseline, and perturb fitted R by ±20%. This is a simplified synthetic circulation surrogate, not a calibrated human digital twin. Grid resolution, assumed initial pressure, constant parameters and same-model data generation limit conclusions.

See [data provenance](DATA_PROVENANCE.md) for units, assumptions, origin and limitations. The configuration lists all experiment settings and seeds. There is no automatic patient-data ingestion.

## Repository layout

- `pipeline.py`: generator, method, metrics, report and verification CLI.
- `config.json`: versioned experiment protocol.
- `tests/`: mathematical, reproducibility and tamper-detection checks.
- `results/`: generated CSV, measured JSON, Markdown report and checksum manifest.
- `.github/workflows/daily.yml`: test, reproduce, verify, then publish changed results.

## Daily automation and setup

The workflow runs on pushes, pull requests, manual dispatch and daily at `51 9 * * *` UTC. Schedules use the default branch; GitHub can delay scheduled runs and can disable schedules on inactive public repositories. Enable Actions in repository settings and inspect the Actions page after the first push. No personal access token or external secrets are needed.

Validation has read-only repository permissions and never retains checkout credentials. Only the separate publish job receives `contents: write`; it runs after successful validation on default-branch schedule/manual events. It reruns tests and verification before committing only `results/`, using the built-in token. Pull requests cannot publish. All external actions are pinned to commit SHAs. Concurrency prevents overlapping publishers; pushes use normal fast-forward semantics and fail safely on competing changes. Branch protection may intentionally block direct bot pushes; in that case reports remain in run artifacts and maintainers can adopt a PR publishing policy.

Each successful run uploads its verified report/data artifact for 30 days and displays the report in the run summary. Identical results produce no empty commits. A daily rerun verifies reproducibility; it does not invent research progress or autonomously modify algorithms. Notifications and branch protections are controlled in GitHub settings. Public repositories may need schedule reactivation after inactivity.

## Numerical and evaluation safeguards

The piecewise-constant exact solution uses -expm1(-dt/(R*C)) for the inflow weight, preserving tiny nonzero contributions that 1-exp(...) can round to zero. Model parameters and initial pressure/inflow must be finite; R, C and dt must be positive, and R*C must be representable. Signed finite inflows remain supported.

## Development history

See [completed improvements and validation](DEVELOPMENT_LOG.md) and the [ordered development backlog](DEVELOPMENT_BACKLOG.md).

## Roadmap

Add independently sourced, license-reviewed public data, stronger baselines and uncertainty estimates before any real-data claims. Keep synthetic and public-data results visibly separate. Clinical deployment is outside this project's scope.

## License

MIT; see [LICENSE](LICENSE).

## 2026-11-13 benchmark extension

Exports all calibration-only R/C losses with a runner-up loss gap and flags indicating whether the best grid value is on an edge. These are finite-grid diagnostics, not confidence regions or a proof of identifiable parameters. A constant equilibrium test demonstrates that different compliances can be indistinguishable up to floating-point roundoff. Holdout data never select grid parameters.

## 2026-11-14 extension

Rejects nonfinite or incomplete calibration observations before grid ranking and empty parameter grids before selection. RMSE scales finite differences before squaring so large representable errors do not overflow; unrepresentable differences fail explicitly. Existing calibration and holdout protocol remains unchanged.

## 2026-11-15 correctness extension

The exact simulator returns pressure after each integration step. time_seconds now correctly labels (i+1)*dt rather than i*dt; flow_interval_start_seconds identifies the start of the preceding piecewise-constant-flow interval. Initial pressure at t=0 is not an exported observation. Pressure values, model parameters and calibration/holdout membership are unchanged; this fixes a one-step time-label error, not a performance gain.

## Independent forcing-step probe

Added a zero-to-constant inflow probe and an independently evaluated two-phase closed form. Every post-step pressure is exported with its analytic reference; tests cover the phase boundary, endpoint, invalid phase sizes and unrepresentable duration. This same-model numerical check is not physiological validation.

## Avoid intermediate flow-product overflow and underflow

The exact update now evaluates R*Q*gain with exponent-scaled multiplication. Valid finite contributions survive intermediate overflow or underflow; truly unrepresentable outputs still fail. Independent extreme-magnitude tests cover both paths, signed/zero products and invalid factors. The idealized model and inference scope are unchanged.

## Validate experiment configuration before simulation

Added validation for a nonempty calibration/forward holdout, integer counts/seed, positive finite parameters/timestep, nonnegative noise, unique nonempty parameter grids and representable time constants/durations. Invalid settings fail before simulation. Tests use a simulation spy and exercise the smallest valid record and singleton calibration grid. No clinical validity or confidence-region interpretation is implied.

## Continuous-ramp forcing convergence probe

Added an independent continuous-linear-inflow closed form and measured endpoint errors for left-endpoint piecewise-constant simulations at 25/50/100 steps over 2 s. Tests verify initial/decay limits, a separately rearranged analytic formula and observed first-order refinement. This is simplified same-model numerical validation, not physiological or clinical validation.

### November 21 development

Replace cancellation-prone time minus tau times gain with a small-argument series below t/tau=0.001. Compare against a 70-digit Decimal analytic integral from 1e-12 through both sides of the switch, without relaxing existing convergence tests. Same-model numerical check, not physiological validation.

### November 24 development

For each R and C grid value, report the minimum calibration RMSE over the other grid parameter. Preserve ties and grid limitations. Hand-grid and permutation/singleton tests independently verify minima. These are discrete nuisance-parameter loss summaries, not confidence intervals or proof of continuous identifiability. No holdout observations enter calibration.

### November 25 development

Refit the same finite grid after additive -1, 0 and +1 mmHg offsets on calibration observations only. Report selected parameters/loss for each offset. Independent hand-grid and invalid-observation tests verify behavior. This is deterministic systematic-bias sensitivity, not a bootstrap confidence region, sensor validation or patient uncertainty.

### November 26 development

Require a nonempty finite loss/R/C grid, nonnegative loss, positive parameters and unique parameter pairs before forming loss profiles. Reject NaN/Infinity, invalid shapes and ambiguous duplicate pairs. Hand-grid and zero-loss/permutation cases retain valid behavior. No confidence-region or clinical claim.

## December 17 — Calibration grid-boundary diagnostic
Exact minimizer summaries now include sampled R/C bounds, whether any tied minimizer touches each lower/upper bound, and whether all minimizers are interior. This exposes a possible truncated search without adding a tolerance or changing fit selection. Interior status does not establish identifiability, uncertainty or global optimality; bounds describe sampled coordinates, including sparse grids. Independent interior/edge/tied/singleton fixtures added. Existing fits, synthetic data and calibration losses unchanged. Next: review bounded-search/model-mismatch evidence and paired flow/pressure provenance before expanding calibration.
