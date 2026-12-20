from math import isclose

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from model import Box


scenarios("../features/box.feature", "../features/solidcraft_commands.feature")


@when(
    parsers.parse("I create a box of {length:g} by {width:g} by {height:g} mm"),
    target_fixture="box",
)
def create_box(length, width, height):
    return Box(length, width, height)


@when(
    parsers.parse("I attempt to create a box of {length:g} by {width:g} by {height:g} mm"),
    target_fixture="error",
)
def attempt_box(length, width, height):
    with pytest.raises(ValueError) as caught:
        Box(length, width, height)
    return caught.value


@then(parsers.parse("its volume is {volume:g} mm3"))
def check_volume(box, volume):
    assert isclose(box.volume, volume)


@then(parsers.parse("its bounding box is {length:g} by {width:g} by {height:g} mm"))
def check_bounds(box, length, width, height):
    assert box.bounding_box == (length, width, height)


@then("a dimension validation error is raised")
def check_error(error):
    assert isinstance(error, ValueError)
    assert str(error) == "Box dimensions must be finite and positive"


@given("the CBPF model", target_fixture="source")
def model_source(docstring):
    return docstring


@when("the model is translated to SolidCraft commands", target_fixture="commands")
def translate_model(source):
    from command_generation import generate_commands

    return generate_commands(source)


@then("the complete SolidCraft command sequence is")
def check_commands(commands, docstring):
    import json

    assert commands == json.loads(docstring)
