"""Exercise the actual pinned CBPF source-to-command pipeline."""

from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.compilation.compiler import compile_model_source


def generate_commands(source: str) -> list[dict]:
    model = compile_model_source(source, "bdd_model.py")
    plan = ShapeTranslator().translate(model)
    return [step.command.to_dict() for step in plan]
