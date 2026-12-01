"""Text on either face, straight or along the rim, checked by where its colour ends up."""

import math
from pathlib import Path

import pytest
from artwork import INK, coloured, png, volume_of
from openscad_testkit import Mesh, Value
from test_cutouts import RADIUS, THICKNESS
from test_images import COIN
from test_outlines import build

# A font the test engine ships; MakerWorld offers many more.
FONT = "DejaVu Sans:style=Bold"
RED = "#FF0000"


def lettered(model: Path, **defines: Value) -> Mesh:
    return build(model, coin="eur_1", top_font=FONT, bottom_font=FONT, **defines)


def points(mesh: Mesh, colour: str = INK) -> list[tuple[float, float, float]]:
    return [vertex for shell in coloured(mesh, colour) for vertex in shell.vertices]


def span(mesh: Mesh, axis: int, colour: str = INK) -> tuple[float, float]:
    values = [point[axis] for point in points(mesh, colour)]
    return min(values), max(values)


def test_text_is_printed_in_its_colour_to_its_depth(model: Path) -> None:
    mesh = lettered(model, top_text="II", top_text_size=6, top_text_depth=-0.4)

    assert len(coloured(mesh, INK)) == 2, "one shell per letter"
    assert span(mesh, 2) == pytest.approx((THICKNESS - 0.4, THICKNESS), abs=1e-3)
    assert span(mesh, 1)[1] - span(mesh, 1)[0] == pytest.approx(6, rel=0.05)


def test_a_second_line_sits_below_the_first(model: Path) -> None:
    one = lettered(model, top_text="HH", top_text_size=3)
    two = lettered(model, top_text="HH", top_text_2="HH", top_text_size=3)

    assert volume_of(two, INK) == pytest.approx(2 * volume_of(one, INK), rel=0.01)
    assert span(two, 1)[1] - span(two, 1)[0] > 2 * (span(one, 1)[1] - span(one, 1)[0])


@pytest.mark.parametrize(("layout", "side"), [("arc_top", 1), ("arc_bottom", -1)])
def test_curved_text_follows_its_side_of_the_rim(model: Path, layout: str, side: int) -> None:
    mesh = lettered(model, top_text="TROLLEY", top_text_layout=layout, top_text_size=2.5)

    ys = [side * y for _, y, _ in points(mesh)]
    distances = [math.hypot(x, y) for x, y, _ in points(mesh)]
    assert min(ys) > 0
    assert min(distances) > RADIUS - 1.5 - 2.5 - 0.5
    assert max(distances) <= RADIUS - 1.5 + 1e-3


def test_curved_second_line_takes_the_opposite_side(model: Path) -> None:
    mesh = lettered(model, top_text="UP", top_text_2="DOWN", top_text_layout="arc_top", top_text_size=2.5)

    low, high = span(mesh, 1)
    assert low < -5 and high > 5


def test_bottom_text_is_mirrored_and_can_repeat_the_top(model: Path) -> None:
    mesh = lettered(
        model, top_text="L", top_text_x=4, bottom_text_repeat=True, bottom_text_color=RED, top_text_size=5
    )

    assert span(mesh, 0, RED) == pytest.approx(tuple(-v for v in reversed(span(mesh, 0))), abs=1e-3)
    assert span(mesh, 2, RED)[0] == 0


@pytest.mark.parametrize("style", ["colour", "cutout"])
def test_text_can_go_right_through(model: Path, style: str) -> None:
    mesh = lettered(model, top_text="I", top_text_size=8, top_text_through=True, top_text_style=style)

    assert mesh.volume() < COIN
    if style == "colour":
        assert span(mesh, 2) == pytest.approx((0, THICKNESS), abs=1e-3)
    else:
        assert not coloured(mesh, INK)
        assert COIN - mesh.volume() > 10


@pytest.mark.parametrize("layout", ["top", "through"])
def test_text_lies_on_top_of_artwork(model: Path, layout: str) -> None:
    png(model, (20, 20, 79, 79))

    art_only = lettered(model, image_layout=layout, top_color=RED)
    both = lettered(model, image_layout=layout, top_color=RED, top_text="H", top_text_size=6)

    assert volume_of(both, INK) > 0
    assert volume_of(both, RED) < volume_of(art_only, RED) - 0.9 * volume_of(both, INK)


def test_holes_win_over_text(model: Path) -> None:
    mesh = lettered(model, top_text="HHHH", hole_shape="circle", hole_diameter=8)

    assert min(math.hypot(x, y) for x, y, _ in points(mesh)) >= 4 - 1e-3


@pytest.mark.parametrize("layout", ["arc_top", "arc_bottom"])
@pytest.mark.parametrize(("word", "size"), [("TROLLEY", 2.5), ("TROLLEY", 3.5), ("MWMW", 3)])
def test_curved_letters_do_not_run_into_each_other(model: Path, layout: str, word: str, size: float) -> None:
    mesh = lettered(model, top_text=word, top_text_layout=layout, top_text_size=size)

    assert len(coloured(mesh, INK)) == len(word), "letters that touch merge into one piece"
