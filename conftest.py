"""Expose Gherkin traceability through standard pytest/JUnit metadata."""

import pytest


def pytest_bdd_apply_tag(tag, function):
    if tag.startswith("SPEC_"):
        pytest.mark.verifies(tag)(function)
        return True
    if tag.startswith("CASE_"):
        pytest.mark.case_id(tag)(function)
        return True


def pytest_bdd_before_scenario(request, feature, scenario):
    specs = sorted({mark.args[0] for mark in request.node.iter_markers("verifies")})
    cases = [mark.args[0] for mark in request.node.iter_markers("case_id")]
    assert specs, "Scenario must identify its specification"
    assert len(cases) == 1, "Scenario must have one stable case identity"
    request.node.user_properties.extend([
        ("verifies", ",".join(specs)),
        ("scenario_id", cases[0]),
        ("backend", "native" if "native" in feature.tags else "stub"),
    ])
