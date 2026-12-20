# Experiment results

## Step 01 — Runner comparison

Status: implementation prepared; execution evidence pending.

Both runners use features/box.feature and model.py. The feature contains six scenario instances (three valid and three invalid). Four additional pytest unit cases check the model independently.

Record the CI run, actual scenario counts, failure propagation check, runtime, runner-specific implementation size and any differences before marking this experiment complete. No CAD geometry has been verified.

## Steps 02–05

Not yet executed. See the acceptance criteria in README.md.

## Command generation integration

Status: implementation prepared; execution evidence pending.

The new shared feature tests real CBPF source compilation and native command serialization at pinned revision cbbf48d7cbce87d3c062305ed4a52414604459f1. Expected: one exact solid.box command for a centered 10 mm cube. Both runners now expect seven scenario instances each. The command expectation was checked against the pinned translator and its existing translation tests; execution remains to be verified. No engine execution or geometric validation is claimed.
