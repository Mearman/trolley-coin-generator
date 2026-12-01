"""Colours cut right through the coin as separate holes, with a wall left where two of them meet."""

from pathlib import Path

import pytest
from artwork import BODY, INK, coloured
from openscad_testkit import Mesh, Segment, Value, loops, narrowest_distance
from PIL import Image, ImageDraw
from test_colour_depth import section_of, space
from test_colours import BLUE, RED, layered_svg
from test_cutouts import THICKNESS
from test_images import SIDE, on

MIDDLE = THICKNESS / 2
# Three shades of clearly different brightness, and limits that separate them from each other and the page.
SHADES = (20, 75, 200)
BANDS: dict[str, Value] = {
    "Top_colours_from": "bands",
    "Top_colour_count": 3,
    "Top_colour_1_limit": 20,
    "Top_colour_2_limit": 55,
    "Top_colour_3_limit": 90,
}
CUT: dict[str, Value] = {
    "Top_colour_1_finish": "cutout",
    "Top_colour_2_finish": "cutout",
    "Top_colour_3_finish": "cutout",
}


def chevron(model: Path) -> None:
    """Three regions that each meet the page and each other along slanted, softened edges."""
    # Drawn large and saved small, which softens the edges and keeps their outlines short.
    side, scale = 160, 4
    image = Image.new("L", (400 * scale, 400 * scale), 255)
    draw = ImageDraw.Draw(image)
    for shade, corners in zip(
        SHADES,
        (
            ((40, 200), (200, 200), (140, 360), (40, 360)),
            ((40, 40), (200, 40), (260, 200), (200, 200)),
            ((200, 40), (360, 40), (360, 360), (140, 360), (200, 200), (260, 200)),
        ),
        strict=True,
    ):
        draw.polygon([(x * scale, y * scale) for x, y in corners], fill=shade)
    image.resize((side, side), Image.Resampling.BOX).save(model.with_name("default.png"))


def outlines(mesh: Mesh, z: float) -> list[list[Segment]]:
    """The closed outlines of the coin's own material where it crosses the height `z`, widest first."""
    return loops(section_of(mesh, BODY, z))


def narrowest(holes: list[list[Segment]]) -> float:
    return min(narrowest_distance(a, b) for i, a in enumerate(holes) for b in holes[i + 1 :])


@pytest.mark.parametrize("wall", [0.8, 1.4])
def test_each_colour_is_its_own_hole_with_a_wall_between(model: Path, wall: float) -> None:
    chevron(model)

    mesh = on(model, "through", Gap_between_colours=wall, **BANDS, **CUT)

    outline, *holes = outlines(mesh, MIDDLE)
    assert len(holes) == 3
    assert len(coloured(mesh, BODY)) == 1
    assert narrowest(holes) == pytest.approx(wall, abs=0.04)


def test_walls_come_out_of_the_colours_not_the_outer_edge(model: Path) -> None:
    chevron(model)

    mesh = on(model, "through", **BANDS, **CUT)

    points = [end for hole in outlines(mesh, MIDDLE)[1:] for segment in hole for end in segment]
    xs, ys = [x for x, _ in points], [y for _, y in points]
    # The artwork is 128 pixels across once saved, and a softened edge moves by about one on each side.
    # Taking the wall from the outer edge would lose several times as much.
    assert (max(xs) - min(xs), max(ys) - min(ys)) == pytest.approx((SIDE, SIDE), abs=2 * SIDE / 128)


def test_named_svg_layers_are_cut_with_a_wall(model: Path) -> None:
    layered_svg(model.with_name("default.svg"), ("colour1", 20), ("colour2", 40))

    mesh = on(model, "through", Top_file_type="svg", Top_colours_from="layers", **CUT)

    holes = outlines(mesh, MIDDLE)[1:]
    assert len(holes) == 2
    assert narrowest(holes) == pytest.approx(0.8, abs=0.01)


def test_one_file_per_colour_is_cut_with_a_wall(model: Path) -> None:
    for name, left in (("default.png", 20), ("second.png", 50)):
        image = Image.new("L", (100, 100), 255)
        ImageDraw.Draw(image).rectangle((left, 20, left + 29, 79), fill=0)
        image.save(model.with_name(name))

    mesh = on(model, "through", Top_colours_from="files", Top_colour_2_PNG="second.png", **CUT)

    holes = outlines(mesh, MIDDLE)[1:]
    assert len(holes) == 2
    assert narrowest(holes) == pytest.approx(0.8, abs=0.04)


def test_a_wall_separates_a_hole_from_a_colour(model: Path) -> None:
    chevron(model)

    mesh = on(model, "through", Top_colour_1_finish="cutout", **BANDS)

    assert coloured(mesh, RED) and not coloured(mesh, INK)
    # The two colours share one opening in the coin, held apart from the hole by the wall.
    holes = outlines(mesh, MIDDLE)[1:]
    assert len(holes) == 2
    assert narrowest(holes) == pytest.approx(0.8, abs=0.04)
    assert space(mesh, RED, BLUE, MIDDLE) < 0.005


def test_colours_that_go_right_through_stay_joined(model: Path) -> None:
    chevron(model)

    mesh = on(model, "through", **BANDS)

    assert len(outlines(mesh, MIDDLE)[1:]) == 1
    assert space(mesh, INK, RED, MIDDLE) < 0.005
    assert space(mesh, RED, BLUE, MIDDLE) < 0.005


def test_depth_by_shade_cannot_go_right_through(model: Path) -> None:
    chevron(model)

    with pytest.raises(RuntimeError, match="right through"):
        on(model, "through", Top_colours_from="relief")


def test_a_wall_too_thin_to_print_is_refused(model: Path) -> None:
    chevron(model)

    with pytest.raises(RuntimeError, match="at least"):
        on(model, "through", Gap_between_colours=0.2, **BANDS, **CUT)
