from math import pi
from types import SimpleNamespace

import pytest

from geometry_checks import check_volume, expected_volume


@pytest.mark.parametrize("expression, expected", [
    ("1000", 1000),
    ("60*40*10 - pi*4**2*10", 24000 - 160*pi),
    ("(2+3)*4/2", 10),
    ("+10 - -2", 12),
])
def test_volume_expression(expression, expected):
    assert expected_volume(expression) == pytest.approx(expected)


@pytest.mark.parametrize("expression", ["sqrt(4)", "body.volume", "True", "1e309", "-5"])
def test_invalid_volume_expression(expression):
    with pytest.raises(ValueError):
        expected_volume(expression)


def test_wrong_measured_volume_fails():
    with pytest.raises(AssertionError, match="Volume: expected"):
        check_volume((SimpleNamespace(volume_mm3=999),), "10**3")
