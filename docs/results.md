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

All four jobs passed in [CI run 50652784710](https://github.com/brainboxemb/exp.2026-017.cbpf-bdd/actions/runs/50652784710), commit 862db4f. Nine stub scenarios remain unchanged. Four native scenarios now include an offset hole. The cube requests six planar faces; both holes request a through-hole inspection (cylinder properties, wall area, centroid and two centerline rays). Only the requested native queries are executed. This does not claim general topology verification.

| Runner | Stub scenarios | Native scenarios | Runner-reported stub time | Runner-reported native time |
| --- | ---: | ---: | ---: | ---: |
| Behave | 9/9 | 4/4 | 0.016 s | 0.684 s |
| pytest-bdd | 9/9 | 4/4 | 0.45 s | 1.58 s |

11/11 checker self-tests passed. Both runners also correctly rejected the deliberately incorrect box length (99 instead of 10) with a nonzero test-failure exit code and a solid.box.length assertion. The original feature is restored in the temporary runner checkout. pytest-bdd also reported a redundant fixture teardown error after the intended assertion. The subsequent change skips that redundant assertion and improves the expected/actual diagnostic; [CI run 50652934996](https://github.com/brainboxemb/exp.2026-017.cbpf-bdd/actions/runs/50652934996) passed all four jobs and confirmed the cleaner diagnostic.

The preceding workflow revision (3c048ef, run 50652726361) failed before jobs started due to YAML corruption during editing. Commit 862db4f corrected the workflow; no CAD test result was obtained from the invalid revision.

## Readable volume expectations

Implementation prepared; execution evidence pending. The centered hole scenario uses an independent volume formula, while the offset hole scenario checks only relevant geometry and omits the redundant volume assertion. Both runners share the same restricted arithmetic evaluator and volume tolerance. Ten unit cases cover numeric and formula inputs, unsupported expressions and a wrong measurement.

## Remaining evaluation

Verify the revised volume scenarios and compare serial/parallel execution with identical timing boundaries, at least three samples per configuration. No framework selection is made yet.
