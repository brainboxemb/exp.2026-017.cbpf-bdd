from ast import literal_eval

import pytest
from pytest_bdd import given, parsers, scenarios, then

from command_generation import (
    CommandCheck, check_invalid_dimension, generate_commands, inspect_geometry,
)

from geometry_checks import check_planar_faces, check_through_hole


scenarios("../features/solidcraft_commands.feature", "../features/solidcraft_geometry.feature")


@given(parsers.parse("{expression}"), target_fixture="expression")
def model_expression(expression):
    return expression


@pytest.fixture
def command_check(expression):
    check = CommandCheck(generate_commands(expression))
    yield check
    if not check.failed:
        check.complete()


@then(parsers.parse("CBPF generates {command}"))
@then(parsers.parse("then {command}"))
def check_command(command_check, command):
    command_check.next(command)


@then("CBPF raises a validation error")
def invalid_dimension(expression):
    check_invalid_dimension(expression)


@pytest.fixture
def geometry(expression):
    with inspect_geometry(expression) as observed:
        yield observed


@pytest.fixture
def bodies(geometry):
    return geometry[0]


@then(parsers.parse("the model contains {count:d} closed solid"))
def closed_solids(bodies, count):
    assert len(bodies) == count
    assert all(body.closed for body in bodies)


@then(parsers.parse("its dimensions are {x:g} by {y:g} by {z:g} mm"))
def dimensions(bodies, x, y, z):
    (body,) = bodies
    assert tuple(b-a for a, b in zip(body.minimum, body.maximum)) == pytest.approx((x, y, z))


@then(parsers.parse("its volume is {volume:g} mm3"))
def volume(bodies, volume):
    (body,) = bodies
    assert body.volume_mm3 == pytest.approx(volume)


@then(parsers.parse("its bounds are {low} to {high}"))
def bounds(bodies, low, high):
    (body,) = bodies
    assert body.minimum == pytest.approx(literal_eval(low))
    assert body.maximum == pytest.approx(literal_eval(high))


@then(parsers.parse("it has {count:d} planar faces"))
def planar_faces(geometry, count):
    bodies, backend = geometry
    check_planar_faces(backend, bodies, count)


@then(parsers.parse("it has a through hole of diameter {diameter:g} mm at {center}"))
def through_hole(geometry, diameter, center):
    bodies, backend = geometry
    check_through_hole(backend, bodies, diameter, literal_eval(center))
