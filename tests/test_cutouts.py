"""Centre holes, pockets and keyring holes, checked by the volume they remove and where they sit."""

import math
from pathlib import Path

import pytest
from openscad_testkit import Value
from test_outlines import build, size

# A 1 euro coin: 23.25 across, 2.33 thick.
RADIUS, THICKNESS = 23.25 / 2, 2.33


def disc(radius: float) -> float:
    """Area of the 128-sided polygon the model draws for a circle of this radius."""
    return 64 * radius**2 * math.sin(math.pi / 64)


def test_circular_centre_hole_removes_a_cylinder(model: Path) -> None:
    mesh = build(model, Coin="eur_1", Centre_hole="circle", Centre_hole_diameter=8)

    assert mesh.volume() == pytest.approx((disc(RADIUS) - disc(4)) * THICKNESS, rel=1e-4)


def test_outline_shaped_hole_leaves_a_ring_of_the_chosen_width(model: Path) -> None:
    mesh = build(model, Coin="gbp_1", Centre_hole="outline", Centre_hole_ring=5)

    inner = [(x, y) for x, y, z in mesh.vertices if z == 0 and math.hypot(x, y) < 8]
    # The pound's flats and its trimmed corners both move in by the ring width.
    assert max(y for _, y in inner) == pytest.approx(23.03 / 2 - 5, abs=1e-3)
    assert max(math.hypot(x, y) for x, y in inner) == pytest.approx(23.43 / 2 - 5, abs=5e-3)  # faceted arc


def test_oversized_hole_is_reduced_to_keep_a_wall(model: Path) -> None:
    mesh = build(model, Coin="eur_1", Centre_hole="circle", Centre_hole_diameter=25)

    assert mesh.volume() == pytest.approx((disc(RADIUS) - disc(RADIUS - 1.2)) * THICKNESS, rel=1e-4)


@pytest.mark.parametrize(("faces", "count"), [("top", 1), ("bottom", 1), ("both", 2)])
def test_recess_removes_its_depth_from_each_chosen_face(model: Path, faces: str, count: int) -> None:
    mesh = build(model, Coin="eur_1", Pocket_faces=faces, Pocket_diameter=10, Pocket_depth=0.6)

    assert mesh.volume() == pytest.approx(disc(RADIUS) * THICKNESS - count * disc(5) * 0.6, rel=1e-4)
    floors = {round(z, 3) for _, _, z in mesh.vertices} - {0, THICKNESS}
    expected = {"top": {THICKNESS - 0.6}, "bottom": {0.6}, "both": {0.6, THICKNESS - 0.6}}[faces]
    assert floors == {round(z, 3) for z in expected}


def test_deep_recesses_keep_a_floor_between_them(model: Path) -> None:
    thin: dict[str, Value] = {"Coin": "custom", "Custom_thickness": 1.0}

    mesh = build(model, Pocket_faces="both", Pocket_depth=1.6, **thin)

    floors = sorted({round(z, 3) for _, _, z in mesh.vertices} - {0, 1.0})
    assert floors == [0.3, 0.7]


def test_keyring_hole_sits_inside_the_edge_at_its_angle(model: Path) -> None:
    mesh = build(
        model,
        Coin="eur_1",
        Keyring_hole=True,
        Keyring_hole_diameter=4,
        Keyring_edge_width=1.6,
        Keyring_angle=0,
    )

    assert mesh.volume() == pytest.approx((disc(RADIUS) - disc(2)) * THICKNESS, rel=1e-4)
    rim = [x for x, y, z in mesh.vertices if z == 0 and abs(y) < 1e-3 and 0 < x < RADIUS - 0.1]
    assert (max(rim), min(rim)) == pytest.approx((RADIUS - 1.6, RADIUS - 5.6), abs=1e-3)


def test_centre_hole_shrinks_to_clear_the_keyring_hole(model: Path) -> None:
    mesh = build(model, Coin="eur_1", Keyring_hole=True, Centre_hole="circle", Centre_hole_diameter=20)

    centre_limit = RADIUS - 1.6 - 4 - 1.2
    expected = disc(RADIUS) - disc(2) - disc(centre_limit)
    assert mesh.volume() == pytest.approx(expected * THICKNESS, rel=1e-4)


@pytest.mark.parametrize("coin", ["gbp_1", "gbp_20p", "cad_1", "myr_50sen"])
def test_every_cutout_together_stays_printable(model: Path, coin: str) -> None:
    mesh = build(
        model,
        Coin=coin,
        Centre_hole="outline",
        Pocket_faces="both",
        Pocket_shape="outline",
        Keyring_hole=True,
    )

    plain = build(model, Coin=coin)
    assert mesh.volume() < plain.volume()
    assert size(mesh) == pytest.approx(size(plain), abs=1e-3)
