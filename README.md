# CBPF BDD experiment

| Repository status | Details |
| --- | --- |
| Lifecycle | Experimental — BDD runner comparison; no final runner selection |
| MAIN | Reference comparison implemented; see the verified run |
| DEV | Not used in this experiment |
| Verification | [Successful run 50662382451](https://github.com/brainboxemb/exp.2026-017.cbpf-bdd/actions/runs/50662382451) at `751dbae` · [all runs](https://github.com/brainboxemb/exp.2026-017.cbpf-bdd/actions) |
| Documentation | [Experiment results](docs/results.md); no published site |
| Release | None; experimental test fixture |

Experiment 2026-017 compares Behave and pytest-bdd for compact executable CBPF specifications. Both use the same features and the actual pinned CBPF library. This is not a new CAD library.

## Two test levels

### 1. Stubbed SolidCraft transport — command generation

```gherkin
Scenario: Create a plate with a hole
  Given Box(60, 40, 10) - Cylinder(d=8, h=20)
  Then CBPF generates solid.box(60, 40, 10)
  And then solid.cylinder(8, 20, operation="cut", targets=["FixtureBody"])
```

The real CBPF frontend, IR, backend and serializer run. A standard mock replaces only the native host callback and returns fixed body identities. The actual emitted requests are checked, including their order, count and every specified parameter. Omitted parameters are not asserted; specify defaults when relevant. No CAD engine is started.

Expected calls use standard Python AST/literal parsing and a small explicit positional mapping for box and cylinder. Other parameters use keywords. They are never evaluated as code. The stub currently handles at most two body operations; it is not a generic CAD simulator.

### 2. Real SolidCraft — geometry inspection

```gherkin
Scenario: Create a box
  Given Box(10, 10, 10)
  Then the model contains 1 closed solid
  And its dimensions are 10 by 10 by 10 mm
  And its volume is 1000 mm3
  And it has 6 planar faces
```

The real SolidCraft backend executes the model in a new native session and retrieves measurements through Forge.measure(). The test compares actual body count, closure, dimensions, volume and (when specified) bounds against independent expectations. Face inspection and ray queries run only when requested. A through-hole check for a Z-axis bore verifies the observed cylindrical radius, axis, XY center, wall area, axial centroid and two unobstructed rays through the center. This is a targeted geometric check, not a general topology proof. The internal native query adapter is tied to the pinned CBPF version. Native observations record trace boundaries immediately before and after Forge.execute(), before Forge.measure() or any test inspection. Consumers can separate actual CBPF output from verification by execution phase, without guessing from command names.

```gherkin
Scenario: Create a plate with an offset hole
  Given Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15)
  Then the model contains 1 closed solid
  And its dimensions are 60 by 40 by 10 mm
  And it has a through hole of diameter 8 mm at [15, 0]
```

Assert only properties relevant to the scenario. Volume is optional; when it matters, use an independent engineering formula rather than a precomputed decimal:

```gherkin
And its volume is 60*40*10 - pi*4**2*10 mm3
```

The same volume step accepts ordinary numbers or arithmetic with `pi`, parentheses and `+ - * / **`. Both runners share the calculation and tolerance. Expressions use the standard Python AST with a restricted numeric evaluator; no arbitrary code is executed.

## Experiment plan

1. Compare both runners with the same compact command scenarios, including invalid input, order and missing/extra commands.
2. Execute both runners with real SolidCraft and independently verify the measured geometry.
3. Compare reporting, amount of step code, maintainability and serial/parallel execution time. Measure three runs per configuration, separate installation from execution, and report median and range.

## Run locally

Python 3.12, a virtual environment and `python -m pip install -r requirements.txt`.

```sh
python -m behave --tags=@stub
python -m pytest tests/test_features.py -m stub
python -m pytest tests/test_command_generation.py tests/test_geometry_checks.py

# Requires a real SolidCraft CLI 0.57.0 on PATH.
python -m behave --tags=@native
python -m pytest tests/test_features.py -m native
```

The native CLI command can also be supplied through SOLIDCRAFT_COMMAND. CI uses the pinned runtime image from the selected CBPF revision and runs the four combinations independently. Native tests fail if the engine is unavailable; they never fall back to a stub.

The Gherkin input is trusted repository Python model code (Box and Cylinder are imported automatically). Expected calls are data, not executable code.

## Documentation traceability

Each scenario carries a stable `@SPEC_...` operation link and a `@CASE_...` scenario identity. Scenario titles remain human-readable and may change independently. A scenario outline shares the scenario ID; its individual JUnit cases remain distinct by their pytest parameter IDs. The pytest-bdd adapter records these tags and backend in standard JUnit testcase properties. Behave uses the same Gherkin tags without changing its test logic. The optional `@example` tag designates one non-parameterized scenario for output capture in documentation. See Experiment 018 for their documentation use.

## Results

See [docs/results.md](docs/results.md). No performance or framework decision is assumed before evidence is available.
