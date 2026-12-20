# Experiment results

## Baseline

The earlier verbose single-box command specification passed both runners and the arithmetic unit suite in [CI run 50651020991](https://github.com/brainboxemb/exp.2026-017.cbpf-bdd/actions/runs/50651020991). The arithmetic smoke example is retired from the active suite.

## Compact specifications and real geometry

[CI run 50652120811](https://github.com/brainboxemb/exp.2026-017.cbpf-bdd/actions/runs/50652120811), commit ef099a1: all four jobs passed with CBPF cbbf48d and SolidCraft 0.57.0 (native jobs verified the CLI version).

| Runner | Stub scenarios | Native scenarios | Runner-reported stub time | Runner-reported native time |
| --- | ---: | ---: | ---: | ---: |
| Behave | 9/9 | 3/3 | 0.023 s | 0.399 s |
| pytest-bdd | 9/9 | 3/3 | 0.31 s | 1.03 s |

Additionally, 11/11 pytest command checker self-tests passed (0.19 s). The times above are a single sample and use different runner timing definitions; they are not a fair performance comparison.

## On-demand geometry inspection

Implementation prepared; execution evidence pending. Nine stub scenarios remain unchanged. Four native scenarios now include an offset hole. The cube requests six planar faces; both holes request a through-hole inspection (cylinder properties, wall area, centroid and two centerline rays). Only the requested native queries are executed. This does not claim general topology verification.

The updated CI also challenges each runner with one deliberately incorrect box expectation and requires a nonzero test-failure exit code. The original feature is restored in the temporary runner checkout.

## Remaining evaluation

Collect the new CI results and compare serial/parallel execution with identical timing boundaries, at least three samples per configuration. No framework selection is made yet.
