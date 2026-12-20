"""Shared inspection steps. Query only the properties requested by a scenario."""

from math import pi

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
