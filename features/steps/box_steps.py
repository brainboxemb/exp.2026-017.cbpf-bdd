from math import isclose

from behave import when, then

from model import Box


@when("I create a box of {length:g} by {width:g} by {height:g} mm")
def create_box(context, length, width, height):
    context.box = Box(length, width, height)


@when("I attempt to create a box of {length:g} by {width:g} by {height:g} mm")
def attempt_box(context, length, width, height):
    context.error = None
    try:
        Box(length, width, height)
    except ValueError as error:
        context.error = error


@then("its volume is {volume:g} mm3")
def check_volume(context, volume):
    assert isclose(context.box.volume, volume)


@then("its bounding box is {length:g} by {width:g} by {height:g} mm")
def check_bounds(context, length, width, height):
    assert context.box.bounding_box == (length, width, height)


@then("a dimension validation error is raised")
def check_error(context):
    assert isinstance(context.error, ValueError)
    assert str(context.error) == "Box dimensions must be finite and positive"
