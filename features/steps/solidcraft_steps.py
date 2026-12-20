from ast import literal_eval
from contextlib import ExitStack

from behave import given, then
from pytest import approx

from command_generation import (
    CommandCheck, check_invalid_dimension, generate_commands, inspect_geometry,
)

from geometry_checks import check_planar_faces, check_through_hole, check_volume


@given("{expression}")
def model_expression(context, expression):
    context.expression = expression


@then("CBPF generates {command}")
def first_command(context, command):
    context.command_check = CommandCheck(generate_commands(context.expression))
    context.command_check.next(command)


@then("then {command}")
def next_command(context, command):
    context.command_check.next(command)


@then("CBPF raises a validation error")
def invalid_dimension(context):
    check_invalid_dimension(context.expression)


@then("the model contains {count:d} closed solid")
def closed_solids(context, count):
    stack = ExitStack()
    context.add_cleanup(stack.close)
    observed = stack.enter_context(inspect_geometry(context.expression))
    context.bodies, context.backend = observed.bodies, observed.backend
    assert len(context.bodies) == count
    assert all(body.closed for body in context.bodies)


@then("its dimensions are {x:g} by {y:g} by {z:g} mm")
def dimensions(context, x, y, z):
    (body,) = context.bodies
    assert tuple(b-a for a, b in zip(body.minimum, body.maximum)) == approx((x, y, z))


@then("its volume is {expression} mm3")
def volume(context, expression):
    check_volume(context.bodies, expression)


@then("its bounds are {low} to {high}")
def bounds(context, low, high):
    (body,) = context.bodies
    assert body.minimum == approx(literal_eval(low))
    assert body.maximum == approx(literal_eval(high))


@then("it has {count:d} planar faces")
def planar_faces(context, count):
    check_planar_faces(context.backend, context.bodies, count)


@then("it has a through hole of diameter {diameter:g} mm at {center}")
def through_hole(context, diameter, center):
    check_through_hole(context.backend, context.bodies, diameter, literal_eval(center))
