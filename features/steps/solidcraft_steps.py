import json

from behave import given, when, then

from command_generation import generate_commands


@given("the CBPF model")
def model_source(context):
    context.source = context.text


@when("the model is translated to SolidCraft commands")
def translate_model(context):
    context.commands = generate_commands(context.source)


@then("the complete SolidCraft command sequence is")
def check_commands(context):
    assert context.commands == json.loads(context.text), (
        f"Actual command sequence: {context.commands!r}"
    )
