from behave.model_core import Status


def after_scenario(context, scenario):
    if scenario.status == Status.passed and hasattr(context, "command_check"):
        context.command_check.complete()
