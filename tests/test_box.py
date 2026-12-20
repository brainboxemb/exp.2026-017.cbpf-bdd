import pytest

from model import Box


def test_volume_and_bounds():
    box = Box(2, 3, 4)
    assert box.volume == 24
    assert box.bounding_box == (2, 3, 4)


@pytest.mark.parametrize("value", [float("nan"), float("inf"), -float("inf")])
def test_non_finite_dimensions(value):
    with pytest.raises(ValueError):
        Box(value, 2, 3)
