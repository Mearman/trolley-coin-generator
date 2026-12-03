"""Raster and vector artwork as colour inlays and cutouts, checked by volume, position and colour."""

import math
from pathlib import Path

import pytest
from artwork import BODY, INK, coloured, png, svg, volume_of
from openscad_testkit import Mesh, Value
from test_cutouts import RADIUS, THICKNESS, disc
from test_outlines import build

# A 1 euro coin with the default rim of 1.5 and artwork at 70% of the space inside it.
SIDE = 0.7 * 2 * (RADIUS - 1.5)
SQUARE = (20, 20, 79, 79)
# Heavier on the left of the picture, so mirroring shows.
LOPSIDED = ((20, 20, 39, 79), (40, 60, 79, 79))
COIN = disc(RADIUS) * THICKNESS


def on(model: Path, faces: str = "top", /, **defines: Value) -> Mesh:
    return build(model, Coin="eur_1", Artwork_faces=faces, **defines)


def lean(shells: list[Mesh]) -> float:
    """Mean x of an inlay's vertices, which is negative when it leans left."""
    points = [x for shell in shells for x, _, _ in shell.vertices]
    return sum(points) / len(points)


def heights(shells: list[Mesh]) -> list[float]:
    return sorted({round(z, 3) for shell in shells for _, _, z in shell.vertices})


def test_png_colour_inlay_has_its_own_closed_shell_to_the_chosen_depth(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(model, Top_colour_1_depth=-0.6)

    (inlay,) = coloured(mesh, INK)
    assert inlay.is_watertight()
    assert inlay.volume() == pytest.approx(SIDE**2 * 0.6, rel=0.01)
    assert heights([inlay]) == [round(THICKNESS - 0.6, 3), THICKNESS]
    assert volume_of(mesh, BODY) + inlay.volume() == pytest.approx(COIN, rel=1e-3)


def test_png_cutout_removes_the_shape_and_adds_no_colour(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(model, Top_colour_1_finish="cutout", Top_colour_1_depth=-0.6)

    assert not coloured(mesh, INK)
    assert mesh.volume() == pytest.approx(COIN - SIDE**2 * 0.6, rel=2e-3)


def test_artwork_is_sized_by_what_is_drawn_not_by_the_margins(model: Path) -> None:
    png(model, (40, 40, 59, 59))

    mesh = on(model)

    assert volume_of(mesh, INK) == pytest.approx(SIDE**2 * 0.6, rel=0.02)


def test_inverted_png_uses_the_light_pixels(model: Path) -> None:
    png(model, SQUARE, paper=0, ink=255)

    mesh = on(model, Top_invert=True)

    assert volume_of(mesh, INK) == pytest.approx(SIDE**2 * 0.6, rel=0.01)


@pytest.mark.parametrize(("canvas", "expected"), [((40, 10), (1.0, 0.25)), ((10, 40), (0.25, 1.0))])
def test_svg_artwork_fits_its_longest_side(
    model: Path, canvas: tuple[int, int], expected: tuple[float, float]
) -> None:
    svg(model, *canvas)

    (inlay,) = coloured(on(model, Top_file_type="svg"), INK)

    low, high = inlay.bounds()
    assert (high[0] - low[0], high[1] - low[1]) == pytest.approx(
        (expected[0] * SIDE, expected[1] * SIDE), abs=0.02
    )


def test_artwork_moves_with_x_and_y(model: Path) -> None:
    png(model, SQUARE)

    (inlay,) = coloured(on(model, Top_size=30, Top_move_right=3, Top_move_up=-2), INK)

    low, high = inlay.bounds()
    assert ((low[0] + high[0]) / 2, (low[1] + high[1]) / 2) == pytest.approx((3, -2), abs=0.02)


def test_bottom_artwork_is_mirrored_so_it_reads_from_below(model: Path) -> None:
    png(model, *LOPSIDED)

    top = coloured(on(model, "top"), INK)
    bottom = coloured(on(model, "bottom", Bottom_file_type="png"), INK)

    assert lean(top) < -0.5
    assert lean(bottom) == pytest.approx(-lean(top), abs=0.05)
    assert heights(bottom) == [0, 0.6]


def test_bottom_artwork_can_be_a_straight_copy_of_the_top(model: Path) -> None:
    png(model, *LOPSIDED)

    top = coloured(on(model, "top"), INK)
    bottom = coloured(on(model, "bottom", Bottom_file_type="png", Mirror_bottom=False), INK)

    assert lean(bottom) == pytest.approx(lean(top), abs=0.05)


def test_both_faces_can_share_artwork_with_their_own_colour_and_depth(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(model, "both", Bottom_colour_1="#FF0000", Bottom_colour_1_depth=-0.4)

    assert volume_of(mesh, INK) == pytest.approx(SIDE**2 * 0.6, rel=0.01)
    assert volume_of(mesh, "#FF0000") == pytest.approx(SIDE**2 * 0.4, rel=0.01)


def test_each_face_can_have_its_own_artwork_and_style(model: Path) -> None:
    png(model, SQUARE)
    svg(model, 40, 10)

    mesh = on(model, "both", Bottom_file_type="svg", Bottom_colour_1_finish="cutout")

    assert volume_of(mesh, INK) == pytest.approx(SIDE**2 * 0.6, rel=0.01)
    removed = (SIDE**2 + SIDE * SIDE / 4) * 0.6
    assert volume_of(mesh, BODY) == pytest.approx(COIN - removed, rel=2e-3)


@pytest.mark.parametrize("style", ["colour", "cutout"])
def test_artwork_can_go_right_through(model: Path, style: str) -> None:
    png(model, SQUARE)

    mesh = on(model, "through", Top_colour_1_finish=style)

    assert volume_of(mesh, BODY) == pytest.approx(COIN - SIDE**2 * THICKNESS, rel=2e-3)
    if style == "colour":
        (inlay,) = coloured(mesh, INK)
        assert heights([inlay]) == [0, THICKNESS]
        assert inlay.volume() == pytest.approx(SIDE**2 * THICKNESS, rel=0.01)
    else:
        assert not coloured(mesh, INK)


def test_holes_win_over_artwork(model: Path) -> None:
    png(model, SQUARE)

    (inlay,) = coloured(on(model, Centre_hole="circle", Centre_hole_diameter=6), INK)

    assert inlay.volume() == pytest.approx((SIDE**2 - disc(3)) * 0.6, rel=0.01)
    assert min(math.hypot(x, y) for x, y, _ in inlay.vertices) >= 3 - 1e-3


def test_artwork_over_a_pocket_sits_on_its_floor(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(model, Pocket_faces="top", Pocket_diameter=8, Pocket_depth=0.5, Top_colour_1_depth=-0.4)

    inlays = coloured(mesh, INK)
    assert sum(s.volume() for s in inlays) == pytest.approx(SIDE**2 * 0.4, rel=0.01)
    assert heights(inlays)[0] == round(THICKNESS - 0.5 - 0.4, 3)


def test_deep_artwork_on_both_faces_of_a_thin_coin_keeps_a_floor(model: Path) -> None:
    png(model, SQUARE)

    mesh = build(
        model,
        Coin="custom",
        Custom_thickness=1.0,
        Artwork_faces="both",
        Top_colour_1_depth=-2,
        Bottom_colour_1_depth=-2,
    )

    assert heights(coloured(mesh, INK)) == [0, 0.3, 0.7, 1.0]


@pytest.mark.parametrize("paper", [255, 0])
def test_an_image_with_nothing_to_select_leaves_a_plain_coin(model: Path, paper: int) -> None:
    png(model, paper=paper)

    mesh = on(model)

    assert mesh.volume() == pytest.approx(COIN, rel=1e-4)


@pytest.mark.parametrize("coin", ["gbp_1", "gbp_20p", "myr_50sen"])
def test_artwork_larger_than_the_face_is_clipped_to_the_rim(model: Path, coin: str) -> None:
    png(model, SQUARE)

    mesh = build(model, Coin=coin, Artwork_faces="top", Top_size=150)

    (inlay,) = coloured(mesh, INK)
    outer = max(math.hypot(x, y) for x, y, _ in mesh.vertices)
    assert max(math.hypot(x, y) for x, y, _ in inlay.vertices) <= outer - 1.4
