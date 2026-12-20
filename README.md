# CBPF BDD experiment

Experiment 2026-017 evaluates executable functional specifications for a future CBPF implementation.

## Objective

Compare Behave and pytest-bdd using the same Gherkin feature files and the same small Python implementation. Determine whether BDD improves the clarity, test coverage and maintenance of CAD requirements without introducing custom test infrastructure.

## Experiment plan

| Step | Experiment | Acceptance criteria |
| --- | --- | --- |
| 01 | Runner comparison | Both runners execute the same feature file, including positive and negative scenarios; failures cause a non-zero exit status. |
| 02 | Parameterized scenarios | Add cases through Examples tables without adding runner-specific steps; demonstrate step reuse across CAD operations. |
| 03 | SolidCraft integration | Verify actual geometry (volume, bounding box, topology) using the same functional specifications; isolate CAD sessions. |
| 04 | Performance | Measure serial and parallel execution separately from installation, with at least three runs per configuration; record versions, test counts, median and range. |
| 05 | Evaluation | Compare readability, runner-specific code, reporting, selection, isolation, performance and maintenance; recommend a framework with supporting evidence. |

## Boundaries

This is a test-method experiment, not the next CBPF implementation. The original arithmetic example is a runner smoke test, not a CAD kernel. The primary experiment now also tests the actual CBPF frontend-to-SolidCraft-command translation using a pinned CBPF source revision. No custom runner, custom CI orchestration or CAD engine is required for command generation. Actual geometry verification remains a separate experiment.

## Run locally

Use Python 3.12 and create a virtual environment:

```sh
python -m venv .venv
```

Activate it (`source .venv/bin/activate` on Linux/macOS, or `.venv\Scripts\Activate.ps1` on Windows PowerShell), then run:

```sh
python -m pip install -r requirements.txt
python -m behave features
python -m pytest tests/test_features.py -q
python -m pytest tests/test_box.py -q
```

Both BDD commands must run the same scenarios. Run all pytest tests with `python -m pytest`. The minimal GitHub Actions workflow runs the two BDD suites and unit tests independently.

## References

- [Behave documentation](https://behave.readthedocs.io/en/stable/)
- [pytest-bdd documentation](https://pytest-bdd.readthedocs.io/en/stable/)
- [pytest documentation](https://docs.pytest.org/)
- [pytest-xdist documentation](https://pytest-xdist.readthedocs.io/)

## Command generation integration test

[features/solidcraft_commands.feature](features/solidcraft_commands.feature) is the main CAD integration example. It contains actual CBPF Python input and the complete expected native JSON command list. Both runners use the same specification. The helper calls the pinned CBPF compiler and SolidCraft shape translator; it does not manufacture the expected command or start a CAD session.

The cube is centered at the origin, so the pinned backend's literal placement convention emits corner [-5, -5, -5]. The assertion compares the whole ordered command sequence, including parameters, identity and count. This verifies generation and serialization of a standalone command, not transmission, runtime-dependent binding or CAD geometry.

```sh
python -m behave features/solidcraft_commands.feature
python -m pytest tests/test_features.py -k centered -v
```
