"""Run real CBPF with either a stubbed transport or the real CAD engine."""

import ast
import json
import os
import shlex
import tempfile
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from unittest.mock import Mock

from cbpf import ForgeError
from cbpf.backend.solidcraft import EmbeddedConnector, SolidCraftBackend
from cbpf.forge import Forge


def load(forge, expression):
    return forge.load_model(f"from cbpf import Box, Cylinder\nmodel = {expression}\n")


def generate_commands(expression):
    # Fixed independent responses, not fabricated geometry. The actual
    # SolidCraft backend must bind the second command to the observed identity.
    host = Mock(side_effect=[
        json.dumps(dict(created_bodies=["FixtureBody"], changed_bodies=[],
                        removed_bodies=[], bodies=["FixtureBody"])),
        json.dumps(dict(created_bodies=[], changed_bodies=["FixtureBody"],
                        removed_bodies=[], bodies=["FixtureBody"])),
    ])
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(connector=EmbeddedConnector(host)))
    model = load(forge, expression)
    with forge:
        forge.execute(model)
    return [
        {"command": call.args[0], "params": json.loads(call.args[1])}
        for call in host.call_args_list
    ]


@dataclass(frozen=True)
class NativeObservation:
    bodies: tuple
    backend: SolidCraftBackend
    execution_start: int
    execution_end: int


@contextmanager
def inspect_geometry(expression):
    # A fresh engine session per scenario. The CLI may be installed directly
    # or supplied as a Docker command by CI. Never substitute stub geometry.
    command = tuple(shlex.split(os.environ.get("SOLIDCRAFT_COMMAND", "solidcraft-cli")))
    with tempfile.TemporaryDirectory(dir=Path.cwd()) as directory:
        forge = Forge()
        backend = SolidCraftBackend(command, workspace=Path(directory))
        forge.configure_backend(backend)
        model = load(forge, expression)
        with forge:
            # Delimit the real CBPF execution before any test inspection.
            # Do not classify requests by name: CBPF may query faces itself.
            start = len(backend.trace)
            result = forge.execute(model)
            end = len(backend.trace)
            assert not result.simulated
            yield NativeObservation(forge.measure(), backend, start, end)


# Positional shorthand is a test convention, not a SolidCraft Python API.
POSITIONAL = {
    "solid.box": ("length", "width", "height"),
    "solid.cylinder": ("diameter", "height"),
}


def expected_command(text):
    """Use standard Python AST and literal evaluation, not a custom grammar."""
    call = ast.parse(text, mode="eval").body
    if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute)
            and isinstance(call.func.value, ast.Name)):
        raise ValueError(f"Expected a native command call: {text}")
    name = f"{call.func.value.id}.{call.func.attr}"
    fields = POSITIONAL.get(name, ())
    if len(call.args) > len(fields):
        raise ValueError(f"Too many positional arguments for {name}")
    params = dict(zip(fields, map(ast.literal_eval, call.args)))
    for keyword in call.keywords:
        if keyword.arg is None or keyword.arg in params:
            raise ValueError(f"Unsupported or duplicate parameter: {keyword.arg}")
        params[keyword.arg] = ast.literal_eval(keyword.value)
    return name, params


class CommandCheck:
    def __init__(self, commands):
        self.commands = commands
        self.index = 0
        self.failed = False

    def next(self, text):
        self.failed = True
        name, params = expected_command(text)
        assert self.index < len(self.commands), f"Missing command {self.index + 1}: {name}"
        actual = self.commands[self.index]
        assert actual["command"] == name, f"Command {self.index + 1}: {actual}"
        for key, value in params.items():
            assert key in actual["params"], f"Missing {name}.{key}: {actual}"
            assert actual["params"][key] == value, (
                f"{name}.{key}: expected {value!r}, got {actual['params'][key]!r}"
            )
        self.index += 1
        self.failed = False

    def complete(self):
        assert self.index == len(self.commands), (
            f"Unexpected commands: {self.commands[self.index:]}"
        )


def check_invalid_dimension(expression):
    try:
        generate_commands(expression)
    except ForgeError as error:
        assert error.code == "INVALID_DIMENSION", error
        assert error.phase == "model_definition", error
    else:
        raise AssertionError("Expected INVALID_DIMENSION")
