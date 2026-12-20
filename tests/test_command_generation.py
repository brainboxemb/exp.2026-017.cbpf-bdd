import pytest

from command_generation import CommandCheck, expected_command


def test_standard_ast_supports_positional_and_named_parameters():
    assert expected_command('solid.cylinder(8, 20, operation="cut", base=[15, 0, -10])') == (
        "solid.cylinder", {"diameter": 8, "height": 20, "operation": "cut", "base": [15, 0, -10]},
    )


@pytest.mark.parametrize("text", [
    "solid.box(1, 2, 3, length=4)",
    "solid.box(1, 2, 3, 4)",
    "solid.box(__import__('os'))",
    "solid.box(**{})",
])
def test_invalid_expected_syntax(text):
    with pytest.raises(ValueError):
        expected_command(text)


def make_check():
    return CommandCheck([
        {"command": "solid.box", "params": {"length": 10, "width": 10, "height": 10}},
        {"command": "solid.cylinder", "params": {"diameter": 8, "height": 20, "operation": "cut"}},
    ])


def test_matching_sequence():
    check = make_check()
    check.next("solid.box(10, 10, 10)")
    check.next('solid.cylinder(8, 20, operation="cut")')
    check.complete()


@pytest.mark.parametrize("wrong", [
    "solid.cylinder(8, 20)",
    "solid.box(20, 10, 10)",
    "solid.box(10, 10, 10, operation='new')",
])
def test_wrong_order_parameter_or_missing_parameter_fails(wrong):
    with pytest.raises(AssertionError):
        make_check().next(wrong)


def test_unexpected_extra_command_fails():
    check = make_check()
    check.next("solid.box(10, 10, 10)")
    with pytest.raises(AssertionError):
        check.complete()


def test_missing_command_fails():
    check = make_check()
    check.next("solid.box(10, 10, 10)")
    check.next("solid.cylinder(8, 20)")
    with pytest.raises(AssertionError):
        check.next("solid.box(10, 10, 10)")
