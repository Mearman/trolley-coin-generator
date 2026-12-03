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
    return build(model, Coin="eur_1", TopFont=FONT, BottomFont=FONT, **defines)


def points(mesh: Mesh, colour: str = INK) -> list[tuple[float, float, float]]:
    return [vertex for shell in coloured(mesh, colour) for vertex in shell.vertices]


def span(mesh: Mesh, axis: int, colour: str = INK) -> tuple[float, float]:
    values = [point[axis] for point in points(mesh, colour)]
    return min(values), max(values)


def test_text_is_printed_in_its_colour_to_its_depth(model: Path) -> None:
    mesh = lettered(model, Top_text="II", Top_text_height=6, Top_text_depth=-0.4)

    assert len(coloured(mesh, INK)) == 2, "one shell per letter"
    assert span(mesh, 2) == pytest.approx((THICKNESS - 0.4, THICKNESS), abs=1e-3)
    assert span(mesh, 1)[1] - span(mesh, 1)[0] == pytest.approx(6, rel=0.05)


def test_a_second_line_sits_below_the_first(model: Path) -> None:
    one = lettered(model, Top_text="HH", Top_text_height=3)
    two = lettered(model, Top_text="HH", Top_text_line_2="HH", Top_text_height=3)

    assert volume_of(two, INK) == pytest.approx(2 * volume_of(one, INK), rel=0.01)
    assert span(two, 1)[1] - span(two, 1)[0] > 2 * (span(one, 1)[1] - span(one, 1)[0])


@pytest.mark.parametrize(("layout", "side"), [("arc_top", 1), ("arc_bottom", -1)])
def test_curved_text_follows_its_side_of_the_rim(model: Path, layout: str, side: int) -> None:
    mesh = lettered(model, Top_text="TROLLEY", Top_text_shape=layout, Top_text_height=2.5)

    ys = [side * y for _, y, _ in points(mesh)]
    distances = [math.hypot(x, y) for x, y, _ in points(mesh)]
    assert min(ys) > 0
    assert min(distances) > RADIUS - 1.5 - 2.5 - 0.5
    assert max(distances) <= RADIUS - 1.5 + 1e-3


def test_curved_second_line_takes_the_opposite_side(model: Path) -> None:
    mesh = lettered(
        model, Top_text="UP", Top_text_line_2="DOWN", Top_text_shape="arc_top", Top_text_height=2.5
    )

    low, high = span(mesh, 1)
    assert low < -5 and high > 5


def test_bottom_text_is_mirrored_and_can_repeat_the_top(model: Path) -> None:
    mesh = lettered(
        model,
        Top_text="L",
        Top_text_move_right=4,
        Bottom_text_copies_top=True,
        Bottom_text_colour=RED,
        Top_text_height=5,
    )

    assert span(mesh, 0, RED) == pytest.approx(tuple(-v for v in reversed(span(mesh, 0))), abs=1e-3)
    assert span(mesh, 2, RED)[0] == 0


def test_bottom_text_can_be_a_straight_copy_of_the_top(model: Path) -> None:
    mesh = lettered(
        model,
        Top_text="L",
        Top_text_move_right=4,
        Bottom_text_copies_top=True,
        Bottom_text_colour=RED,
        Top_text_height=5,
        Mirror_bottom=False,
    )

    assert span(mesh, 0, RED) == pytest.approx(span(mesh, 0), abs=1e-3)
    assert span(mesh, 2, RED)[0] == 0


@pytest.mark.parametrize("style", ["colour", "cutout"])
def test_text_can_go_right_through(model: Path, style: str) -> None:
    mesh = lettered(
        model, Top_text="I", Top_text_height=8, Top_text_right_through=True, Top_text_finish=style
    )

    assert mesh.volume() < COIN
    if style == "colour":
        assert span(mesh, 2) == pytest.approx((0, THICKNESS), abs=1e-3)
    else:
        assert not coloured(mesh, INK)
        assert COIN - mesh.volume() > 10


@pytest.mark.parametrize("layout", ["top", "through"])
def test_text_lies_on_top_of_artwork(model: Path, layout: str) -> None:
    png(model, (20, 20, 79, 79))

    art_only = lettered(model, Artwork_faces=layout, Top_colour_1=RED)
    both = lettered(model, Artwork_faces=layout, Top_colour_1=RED, Top_text="H", Top_text_height=6)

    assert volume_of(both, INK) > 0
    assert volume_of(both, RED) < volume_of(art_only, RED) - 0.9 * volume_of(both, INK)


def test_holes_win_over_text(model: Path) -> None:
    mesh = lettered(model, Top_text="HHHH", Centre_hole="circle", Centre_hole_diameter=8)

    assert min(math.hypot(x, y) for x, y, _ in points(mesh)) >= 4 - 1e-3


@pytest.mark.parametrize("layout", ["arc_top", "arc_bottom"])
@pytest.mark.parametrize(("word", "size"), [("TROLLEY", 2.5), ("TROLLEY", 3.5), ("MWMW", 3)])
def test_curved_letters_do_not_run_into_each_other(model: Path, layout: str, word: str, size: float) -> None:
    mesh = lettered(model, Top_text=word, Top_text_shape=layout, Top_text_height=size)

    assert len(coloured(mesh, INK)) == len(word), "letters that touch merge into one piece"


@pytest.mark.parametrize("pocket", [0.3, 1.4])
def test_raised_text_in_a_pocket_ends_level_with_the_face(model: Path, pocket: float) -> None:
    mesh = lettered(
        model,
        Top_text="II",
        Top_text_height=6,
        Top_text_depth=0.6,
        Pocket_faces="top",
        Pocket_diameter=20,
        Pocket_depth=pocket,
    )

    assert span(mesh, 2) == pytest.approx((THICKNESS - 0.6, THICKNESS), abs=2e-3)
    assert mesh.bounds()[1][2] == pytest.approx(THICKNESS, abs=1e-3)


def test_raised_text_in_pockets_on_a_thin_coin_never_passes_the_faces(model: Path) -> None:
    mesh = build(
        model,
        Coin="custom",
        Custom_thickness=1.0,
        TopFont=FONT,
        BottomFont=FONT,
        Top_text="II",
        Bottom_text="II",
        Top_text_height=6,
        Bottom_text_height=6,
        Top_text_depth=0.6,
        Bottom_text_depth=0.6,
        Pocket_faces="both",
        Pocket_diameter=20,
    )

    low, high = span(mesh, 2)
    assert low >= -1e-3
    assert high <= 1.0 + 1e-3
    assert mesh.bounds()[0][2] == pytest.approx(0, abs=1e-3)
    assert mesh.bounds()[1][2] == pytest.approx(1.0, abs=1e-3)


@pytest.mark.parametrize(("cull", "shells"), [(True, 1), (False, 2)])
def test_a_cut_through_o_loses_its_floating_middle_unless_asked_to_keep_it(
    model: Path, cull: bool, shells: int
) -> None:
    mesh = lettered(
        model,
        Top_text="O",
        Top_text_height=10,
        Top_text_right_through=True,
        Top_text_finish="cutout",
        Cull_loose_pieces=cull,
    )

    assert len(mesh.shells()) == shells


def test_culling_fills_a_cut_through_o_to_a_solid_hole(model: Path) -> None:
    kept = lettered(
        model,
        Top_text="O",
        Top_text_height=10,
        Top_text_right_through=True,
        Top_text_finish="cutout",
        Cull_loose_pieces=False,
    )
    culled = lettered(
        model,
        Top_text="O",
        Top_text_height=10,
        Top_text_right_through=True,
        Top_text_finish="cutout",
        Cull_loose_pieces=True,
    )

    assert culled.volume() < kept.volume() - 5


def test_cut_out_text_can_keep_a_coloured_floor(model: Path) -> None:
    mesh = lettered(
        model,
        Top_text="I",
        Top_text_height=8,
        Top_text_depth=-0.6,
        Top_text_finish="cutout",
        Top_text_floor=0.2,
        Top_text_floor_colour=RED,
    )

    assert span(mesh, 2, RED) == pytest.approx((THICKNESS - 0.6, THICKNESS - 0.4), abs=2e-3)
    plain = lettered(model, Top_text="I", Top_text_height=8, Top_text_depth=-0.6, Top_text_finish="cutout")
    assert mesh.volume() > plain.volume(), "the floor fills the bottom of the recess, so the coin is heavier"
    assert not coloured(plain, RED)


def test_a_floor_never_fills_the_whole_recess(model: Path) -> None:
    mesh = lettered(
        model,
        Top_text="I",
        Top_text_height=8,
        Top_text_depth=-0.6,
        Top_text_finish="cutout",
        Top_text_floor=1,
        Top_text_floor_colour=RED,
    )

    low, high = span(mesh, 2, RED)
    assert high - low == pytest.approx(0.4, abs=2e-3)
    assert high == pytest.approx(THICKNESS - 0.2, abs=2e-3)
