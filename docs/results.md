# Experiment results

## Baseline

The earlier verbose single-box command specification passed both runners and the arithmetic unit suite in [CI run 50651020991](https://github.com/brainboxemb/exp.2026-017.cbpf-bdd/actions/runs/50651020991). The arithmetic smoke example is retired from the active suite.

## Compact specifications and real geometry

Status: implementation prepared; execution evidence pending.

- Stub: nine scenario instances, including Boolean cut, translated placement, invalid dimensions and exact command order/count.
- Native: three scenarios, with actual SolidCraft 0.57.0 measurements of a cube, plate with hole and centered bounds.
- Both suites run with both frameworks against CBPF revision cbbf48d7cbce87d3c062305ed4a52414604459f1.
- The stub uses the existing EmbeddedConnector host boundary; only replies are mocked. Native uses a real engine.
- Command shorthand is limited to the documented positional mapping; native geometry checks do not yet prove hole location/topology.
- Record actual CI runs, scenario counts, failure propagation and runtime before marking this experiment complete.
