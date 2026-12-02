"""Artwork fitted inside the rim stays whole whatever its shape; fitted across the face it can be cropped."""

import math
from pathlib import Path

import pytest
from artwork import INK, coloured, png, volume_of
from openscad_testkit import Mesh, Value
from test_cutouts import RADIUS
from test_images import on
from test_outlines import build

# Where the rim ends: the default margin of 1.5 inside a 1 euro coin.
ROOM = RADIUS - 1.5
INLAY_DEPTH = 0.6
# The share of the largest size that fits which the fit may lose, because it turns the shape in steps.
LOSS = 1 - math.cos(math.pi / 16)
# A square of side 2 * ROOM, which is what fitting across at 100% draws.
SQUARE_AREA = (2 * ROOM) ** 2
SQUARE = (20, 20, 79, 79)
# Twice as wide as it is tall and well off the middle of its picture.
OFF_CENTRE_WIDE = (5, 8, 44, 27)


def farthest(mesh: Mesh) -> float:
    """The greatest distance of any ink from the middle of the coin."""
    return max(math.hypot(x, y) for shell in coloured(mesh, INK) for x, y, _ in shell.vertices)


def area(mesh: Mesh) -> float:
    return volume_of(mesh, INK) / INLAY_DEPTH


@pytest.mark.parametrize("box", [SQUARE, OFF_CENTRE_WIDE, (50, 5, 69, 94)])
def test_the_farthest_point_of_any_shape_meets_the_rim_without_crossing_it(
    model: Path, box: tuple[int, int, int, int]
) -> None:
    png(model, box)

    mesh = on(model, Top_fit="inside", Top_size=100)

    assert ROOM * (1 - LOSS) - 0.02 <= farthest(mesh) <= ROOM + 0.02


def test_a_square_fitted_inside_is_whole(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(model, Top_fit="inside", Top_size=100)

    # Its corners are the farthest points, so it is a square whose half diagonal is the room.
    assert SQUARE_AREA / 2 * (1 - LOSS) ** 2 * 0.98 <= area(mesh) <= SQUARE_AREA / 2 * 1.02


def test_a_wide_shape_fitted_inside_is_whole(model: Path) -> None:
    png(model, OFF_CENTRE_WIDE)

    mesh = on(model, Top_fit="inside", Top_size=100)

    # Twice as wide as tall, so its half diagonal is the room when its area is 1.6 times the room squared.
    assert 1.6 * ROOM**2 * (1 - LOSS) ** 2 * 0.98 <= area(mesh) <= 1.6 * ROOM**2 * 1.02


def test_a_square_fitted_across_at_full_size_loses_its_corners(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(model, Top_fit="across", Top_size=100)

    assert area(mesh) < 0.9 * SQUARE_AREA


@pytest.mark.parametrize("percent", [40, 75])
def test_the_size_is_a_share_of_the_largest_that_fits(model: Path, percent: int) -> None:
    png(model, OFF_CENTRE_WIDE)

    mesh = on(model, Top_fit="inside", Top_size=percent)

    assert farthest(mesh) == pytest.approx(percent / 100 * ROOM, abs=ROOM * LOSS + 0.02)


def test_each_face_has_its_own_fit(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(
        model,
        "both",
        Bottom_file_type="png",
        Top_fit="inside",
        Top_size=100,
        Bottom_fit="across",
        Bottom_size=100,
    )

    top = [s for s in coloured(mesh, INK) if min(z for _, _, z in s.vertices) > 0]
    bottom = [s for s in coloured(mesh, INK) if max(z for _, _, z in s.vertices) < 1]
    assert sum(s.volume() for s in top) / INLAY_DEPTH > 0.95 * SQUARE_AREA / 2 * (1 - LOSS) ** 2
    assert sum(s.volume() for s in bottom) / INLAY_DEPTH < 0.9 * SQUARE_AREA


def lettered(model: Path, **defines: Value) -> Mesh:
    return build(model, Coin="eur_1", TopFont="DejaVu Sans:style=Bold", **defines)


def test_straight_text_too_long_for_the_face_shrinks_until_it_fits(model: Path) -> None:
    mesh = lettered(model, Top_text="TROLLEY TOKEN", Top_text_height=8)

    ys = [y for shell in coloured(mesh, INK) for _, y, _ in shell.vertices]
    assert ROOM * (1 - LOSS) - 0.1 <= farthest(mesh) <= ROOM + 0.02
    assert max(ys) - min(ys) < 4, "the letters are smaller than the height set"


def test_text_that_already_fits_keeps_the_height_set(model: Path) -> None:
    mesh = lettered(model, Top_text="II", Top_text_height=6)

    ys = [y for shell in coloured(mesh, INK) for _, y, _ in shell.vertices]
    assert max(ys) - min(ys) == pytest.approx(6, rel=0.05)


def test_fixed_text_keeps_its_height_and_is_cropped_by_the_rim(model: Path) -> None:
    mesh = lettered(model, Top_text="TROLLEY TOKEN", Top_text_height=8, Top_text_fit="fixed")

    ys = [y for shell in coloured(mesh, INK) for _, y, _ in shell.vertices]
    assert max(ys) - min(ys) > 7.5
    assert farthest(mesh) <= ROOM + 0.02
