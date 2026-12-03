"""Artwork raised above a face, and artwork drawn as lines round each colour."""

from pathlib import Path

import pytest
from artwork import BODY, INK, coloured, png, volume_of
from openscad_testkit import Mesh, Value
from test_colour_depth import space
from test_colours import BLUE, RED
from test_cut_walls import BANDS, chevron, narrowest, outlines
from test_cutouts import THICKNESS, disc
from test_images import COIN, SIDE, SQUARE, on

HEIGHT = 0.6
ABOVE = THICKNESS + HEIGHT / 2
BELOW = THICKNESS - HEIGHT / 2
RAISED: dict[str, Value] = {
    "Top_colour_1_depth": HEIGHT,
    "Top_colour_2_depth": HEIGHT,
    "Top_colour_3_depth": HEIGHT,
}
SUNK: dict[str, Value] = {
    "Top_colour_1_finish": "cutout",
    "Top_colour_2_finish": "cutout",
    "Top_colour_3_finish": "cutout",
}
LINE = 0.8
# One pixel of the chevron on the coin: a soft edge between two colours leaves a fringe of a third this wide.
PIXEL = SIDE / 128
# The outline tests draw a little smaller, so that the rim does not clip the outside of the line.
SMALL = SIDE * 6 / 7


def ring(outer: float, inner: float) -> float:
    return outer**2 - inner**2


def heights_of(mesh: Mesh, colour: str) -> tuple[float, float]:
    zs = [z for shell in coloured(mesh, colour) for _, _, z in shell.vertices]
    return min(zs), max(zs)


@pytest.mark.parametrize(
    ("layout", "expected"),
    [("top", (THICKNESS, THICKNESS + HEIGHT)), ("bottom", (-HEIGHT, 0.0))],
)
def test_raised_artwork_stands_on_its_face(model: Path, layout: str, expected: tuple[float, float]) -> None:
    png(model, SQUARE)

    mesh = on(model, layout, Top_colour_1_depth=HEIGHT, Bottom_colour_1_depth=HEIGHT)

    assert heights_of(mesh, INK) == pytest.approx(expected, abs=0.002)
    assert volume_of(mesh, INK) == pytest.approx(SIDE**2 * HEIGHT, rel=0.01)
    assert volume_of(mesh, BODY) == pytest.approx(COIN, rel=1e-4)


def test_raised_artwork_on_both_faces(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(model, "both", Top_colour_1_depth=HEIGHT, Bottom_colour_1_depth=0.4)

    assert heights_of(mesh, INK) == pytest.approx((-0.4, THICKNESS + HEIGHT), abs=0.002)


def test_raised_height_is_not_limited_by_the_thickness(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(model, "both", Top_colour_1_depth=2, Bottom_colour_1_depth=2)

    assert heights_of(mesh, INK) == pytest.approx((-2, THICKNESS + 2), abs=0.002)


@pytest.mark.parametrize("border", [0.8, 1.4])
def test_raised_colours_stand_apart_by_the_border(model: Path, border: float) -> None:
    chevron(model)

    mesh = on(model, Gap_between_colours=border, **BANDS, **RAISED)

    for first, second in ((INK, RED), (INK, BLUE), (RED, BLUE)):
        assert border - 0.04 <= space(mesh, first, second, ABOVE) <= border + PIXEL, (first, second)


def test_a_border_of_nothing_lets_raised_colours_meet(model: Path) -> None:
    chevron(model)

    mesh = on(model, Gap_between_colours=0, **BANDS, **RAISED)

    assert space(mesh, INK, RED, ABOVE) < 0.005


def test_sunk_colours_keep_a_border_between_their_pockets(model: Path) -> None:
    chevron(model)

    mesh = on(model, **BANDS, **SUNK)

    holes = outlines(mesh, BELOW)[1:]
    assert len(holes) == 3
    assert narrowest(holes) == pytest.approx(0.8, abs=0.04)


def test_raised_outline_is_a_line_round_the_shape(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(model, Top_colour_1_depth=HEIGHT, Top_outlines_only=True, Top_size=60)

    expected = ring(SMALL + LINE, SMALL - LINE) * HEIGHT
    assert volume_of(mesh, INK) == pytest.approx(expected, rel=0.03)
    assert volume_of(mesh, BODY) == pytest.approx(COIN, rel=1e-4)


def test_sunk_outline_is_a_groove_round_the_shape(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(model, Top_colour_1_finish="cutout", Top_outlines_only=True, Outline_width=1.2, Top_size=60)

    assert COIN - mesh.volume() == pytest.approx(ring(SMALL + 1.2, SMALL - 1.2) * 0.6, rel=0.03)


def test_colour_outline_is_inlaid(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(model, Top_outlines_only=True, Top_size=60)

    assert heights_of(mesh, INK) == pytest.approx((THICKNESS - 0.6, THICKNESS), abs=0.002)
    assert volume_of(mesh, INK) == pytest.approx(ring(SMALL + LINE, SMALL - LINE) * 0.6, rel=0.03)


def test_outlines_of_neighbouring_colours_share_one_line(model: Path) -> None:
    chevron(model)

    mesh = on(model, Top_outlines_only=True, **BANDS, **RAISED)

    for first, second in ((INK, RED), (RED, BLUE)):
        assert space(mesh, first, second, ABOVE) < 0.005, (first, second)
    assert space(mesh, INK, BLUE, ABOVE) < PIXEL


def test_each_face_chooses_outlines_for_itself(model: Path) -> None:
    png(model, SQUARE)

    sizes: dict[str, Value] = {"Top_size": 60, "Bottom_size": 60}

    mesh = on(
        model,
        "both",
        Top_colour_1_depth=HEIGHT,
        Bottom_colour_1_depth=HEIGHT,
        Bottom_outlines_only=True,
        **sizes,
    )

    total = (SMALL**2 + ring(SMALL + LINE, SMALL - LINE)) * HEIGHT
    assert volume_of(mesh, INK) == pytest.approx(total, rel=0.03)


def test_raised_artwork_in_a_recess_keeps_the_coin_thickness(model: Path) -> None:
    png(model, SQUARE)

    # The pocket is as deep as the artwork is tall, whatever depth the setting names, so the artwork ends level with the face.
    mesh = on(model, Top_colour_1_depth=HEIGHT, Pocket_faces="top", Pocket_diameter=20, Pocket_depth=0.8)

    assert heights_of(mesh, INK) == pytest.approx((THICKNESS - HEIGHT, THICKNESS), abs=0.002)
    assert mesh.bounds()[1][2] == pytest.approx(THICKNESS, abs=1e-3)


def test_a_pocket_with_nothing_raised_in_it_keeps_its_own_depth(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(model, Top_colour_1_depth=-0.3, Pocket_faces="top", Pocket_diameter=20, Pocket_depth=0.8)

    assert heights_of(mesh, INK) == pytest.approx((THICKNESS - 0.8 - 0.3, THICKNESS - 0.8), abs=0.002)


def test_holes_go_through_raised_artwork(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(model, Top_colour_1_depth=HEIGHT, Centre_hole="circle", Centre_hole_diameter=6)

    assert volume_of(mesh, INK) == pytest.approx((SIDE**2 - disc(3)) * HEIGHT, rel=0.01)


def test_depth_by_shade_can_rise_in_steps(model: Path) -> None:
    chevron(model)

    mesh = on(model, Top_colours_from="relief", Top_colour_1_depth=0.9)

    zs = sorted({round(z, 1) for shell in coloured(mesh, INK) for _, _, z in shell.vertices})
    assert zs[-3:] == pytest.approx([THICKNESS + 0.3, THICKNESS + 0.6, THICKNESS + 0.9], abs=0.051)


def test_right_through_takes_no_notice_of_the_sign(model: Path) -> None:
    png(model, SQUARE)

    sunk = on(model, "through", Top_colour_1_depth=-HEIGHT)
    risen = on(model, "through", Top_colour_1_depth=HEIGHT)

    assert risen.bounds() == sunk.bounds()
    assert volume_of(risen, INK) == pytest.approx(volume_of(sunk, INK), rel=1e-6)


def test_one_face_can_mix_raised_and_sunk_colours(model: Path) -> None:
    chevron(model)

    mesh = on(model, **BANDS, Top_colour_1_depth=HEIGHT, Top_colour_2_depth=-HEIGHT)

    assert heights_of(mesh, INK) == pytest.approx((THICKNESS, THICKNESS + HEIGHT), abs=0.002)
    assert heights_of(mesh, RED) == pytest.approx((THICKNESS - HEIGHT, THICKNESS), abs=0.002)


@pytest.mark.parametrize(
    ("depth", "expected"), [(HEIGHT, (THICKNESS, THICKNESS + HEIGHT)), (-0.4, (THICKNESS - 0.4, THICKNESS))]
)
def test_the_sign_raises_or_sinks_text(model: Path, depth: float, expected: tuple[float, float]) -> None:
    mesh = on(model, "off", Top_text="I", Top_text_height=8, Top_text_depth=depth)

    assert heights_of(mesh, INK) == pytest.approx(expected, abs=0.002)


@pytest.mark.parametrize("what", ["artwork", "text"])
def test_a_cutout_that_rises_is_refused(model: Path, what: str) -> None:
    png(model, SQUARE)
    defines: dict[str, Value] = (
        {"Top_colour_1_finish": "cutout", "Top_colour_1_depth": HEIGHT}
        if what == "artwork"
        else {"Top_text": "I", "Top_text_finish": "cutout", "Top_text_depth": HEIGHT}
    )

    with pytest.raises(RuntimeError, match="negative depth"):
        on(model, **defines)


def test_a_depth_of_nothing_is_refused(model: Path) -> None:
    png(model, SQUARE)

    with pytest.raises(RuntimeError, match="cannot be 0"):
        on(model, Top_colour_1_depth=0)


def test_outlines_cannot_be_cut_right_through(model: Path) -> None:
    png(model, SQUARE)

    with pytest.raises(RuntimeError, match="loose"):
        on(model, "through", Top_colour_1_finish="cutout", Top_outlines_only=True)
