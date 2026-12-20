"""Shared inspection steps. Query only the properties requested by a scenario."""

import ast
import operator
from math import isfinite, pi

from pytest import approx


def query(backend, command, params):
    # Same native inspection boundary as the pinned CBPF integration tests.
    return backend._payload(backend._require_session().call(
        "execute", {"command": command, "params": params}
    ))


def faces(backend, body):
    return query(backend, "model.faces", {"body": body.name})["faces"]


def check_planar_faces(backend, bodies, count):
    (body,) = bodies
    observed = faces(backend, body)
    assert sum(face.get("plane_normal") is not None for face in observed) == count


def check_through_hole(backend, bodies, diameter, center):
    """Check a full-height Z-axis bore using wall geometry and opposing rays."""
    (body,) = bodies
    low, high = body.minimum[2], body.maximum[2]
    x, y = center
    matches = [
        face for face in faces(backend, body)
        if face.get("cylinder")
        and face["cylinder"]["radius"] == approx(diameter / 2, abs=1e-5, rel=0)
        and face["cylinder"]["origin"][:2] == approx(center, abs=1e-5, rel=0)
        and tuple(map(abs, face["cylinder"]["axis"])) == approx((0, 0, 1))
    ]
    assert matches, f"No cylindrical wall for diameter {diameter} at {center}"
    area = sum(face["area"] for face in matches)
    assert area == approx(pi * diameter * (high - low), abs=0.01, rel=0)
    axial_center = sum(face["area"] * face["centroid"][2] for face in matches) / area
    assert axial_center == approx((low + high) / 2, abs=1e-5, rel=0)

    rays = [
        {"origin": [x, y, high + 1], "dir": [0, 0, -1]},
        {"origin": [x, y, low - 1], "dir": [0, 0, 1]},
    ]
    result = query(backend, "view.pick", {
        "rays": rays, "bodies": [body.name], "clouds": False,
    })
    assert result["frame"] == "rays"
    assert not result.get("warnings")
    assert result["hits"] == [None, None], result


# Standard Python expression syntax, restricted to numeric arithmetic.
_BINARY = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.Div: operator.truediv, ast.Pow: operator.pow,
}
_UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def expected_volume(expression):
    def number(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.Name) and node.id == "pi":
            return pi
        if isinstance(node, ast.BinOp) and type(node.op) in _BINARY:
            return _BINARY[type(node.op)](number(node.left), number(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY:
            return _UNARY[type(node.op)](number(node.operand))
        raise ValueError(f"Unsupported volume expression: {expression}")

    value = number(ast.parse(expression, mode="eval").body)
    if type(value) not in (int, float) or not isfinite(value) or value < 0:
        raise ValueError(f"Expected a finite nonnegative volume: {expression}")
    return value


def check_volume(bodies, expression):
    (body,) = bodies
    expected = expected_volume(expression)
    assert body.volume_mm3 == approx(expected), (
        f"Volume: expected {expression} = {expected} mm3, "
        f"got {body.volume_mm3} mm3"
    )
