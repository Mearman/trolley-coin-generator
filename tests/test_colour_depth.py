"""The space left around coloured shapes so that a slicer keeps their depth, measured on cross-sections."""

from collections.abc import Callable
from pathlib import Path

import pytest
from artwork import BODY, INK, coloured, png, volume_of
from openscad_testkit import Mesh, Segment, Value, narrowest_distance, section
from PIL import Image
from test_colours import RED, shades
from test_cutouts import THICKNESS
from test_images import SQUARE, on
from test_outlines import build

# Bambu Studio joins outlines closer than twice the `slice_closing_radius` its print profile sets.
JOINED_BELOW = 2 * 0.049
# The space the model promises around a shape whose depth is to be kept.
KEPT = 0.13


def section_of(mesh: Mesh, colour: str, z: float) -> list[Segment]:
    """The outline of every shell of one colour where it crosses the height `z`."""
    return [segment for shell in coloured(mesh, colour) for segment in section(shell, z)]


def space(mesh: Mesh, first: str, second: str, z: float) -> float:
    """The narrowest distance between two colours at one height."""
    return narrowest_distance(section_of(mesh, first, z), section_of(mesh, second, z))


Scene = Callable[[Path], tuple[str, dict[str, Value], list[tuple[str, str]], float]]
TOP = THICKNESS - 0.3
BOTTOM = 0.3


def one_shape(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    png(model, SQUARE)
    return "top", {}, [(BODY, INK)], TOP


def bottom_shape(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    png(model, SQUARE)
    return "bottom", {}, [(BODY, INK)], BOTTOM


def touching_bands(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    shades(model)
    return "top", {"Top_colours_from": "bands"}, [(BODY, INK), (BODY, RED), (INK, RED)], TOP


def overlapping_files(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    png(model, (20, 20, 59, 79))
    png(model, (40, 20, 79, 79), name="second.png")
    return (
        "top",
        {"Top_colours_from": "files", "Top_colour_2_PNG": "second.png"},
        [(BODY, INK), (BODY, RED), (INK, RED)],
        TOP,
    )


def relief(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    shades(model)
    return "top", {"Top_colours_from": "relief", "Top_colour_1_depth": -0.9}, [(BODY, INK)], THICKNESS - 0.45


def text_over_artwork(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    png(model, SQUARE)
    defines: dict[str, Value] = {"Top_colour_1": RED, "Top_text": "H", "Top_text_height": 6}
    return "top", defines, [(BODY, RED), (INK, RED)], TOP


def on_a_recess_floor(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    png(model, SQUARE)
    return "top", {"Pocket_faces": "top", "Pocket_depth": 0.5}, [(BODY, INK)], THICKNESS - 0.5 - 0.3


def text_on_through_artwork(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    png(model, SQUARE)
    defines: dict[str, Value] = {"Top_colour_1": RED, "Bottom_text": "H", "Bottom_text_height": 6}
    return "through", defines, [(RED, INK)], BOTTOM


def artwork_beside_through_text(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    png(model, SQUARE)
    defines: dict[str, Value] = {
        "Top_colour_1": RED,
        "Top_text": "I",
        "Top_text_height": 6,
        "Top_text_right_through": True,
    }
    return "top", defines, [(BODY, RED), (INK, RED)], TOP


def text_alone(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    return "off", {"Top_text": "H", "Top_text_height": 6}, [(BODY, INK)], TOP


SCENES: list[Scene] = [
    text_alone,
    one_shape,
    bottom_shape,
    touching_bands,
    overlapping_files,
    relief,
    text_over_artwork,
    on_a_recess_floor,
    text_on_through_artwork,
    artwork_beside_through_text,
]


@pytest.mark.parametrize("scene", SCENES)
def test_keeping_colour_depth_spaces_every_shallow_colour(model: Path, scene: Scene) -> None:
    layout, defines, pairs, z = scene(model)

    mesh = on(model, layout, Keep_colour_depth=True, **defines)

    for first, second in pairs:
        assert space(mesh, first, second, z) == pytest.approx(KEPT, abs=0.003), (first, second)
    assert KEPT > JOINED_BELOW


@pytest.mark.parametrize("scene", SCENES)
def test_colours_otherwise_stay_close_enough_to_print_joined(model: Path, scene: Scene) -> None:
    layout, defines, pairs, z = scene(model)

    mesh = on(model, layout, **defines)

    for first, second in pairs:
        assert space(mesh, first, second, z) < JOINED_BELOW, (first, second)


def test_colour_right_through_stays_joined(model: Path) -> None:
    png(model, SQUARE)

    mesh = on(model, "through", Keep_colour_depth=True)

    assert space(mesh, BODY, INK, THICKNESS / 2) < 0.005


def test_text_right_through_stays_joined(model: Path) -> None:
    mesh = on(
        model, "off", Keep_colour_depth=True, Top_text="I", Top_text_height=8, Top_text_right_through=True
    )

    assert space(mesh, BODY, INK, THICKNESS / 2) < 0.005


def test_the_space_comes_from_the_coin_and_leaves_depth_and_shape_alone(model: Path) -> None:
    png(model, SQUARE)

    tight = on(model)
    kept = on(model, Keep_colour_depth=True)

    assert volume_of(kept, INK) == pytest.approx(volume_of(tight, INK), rel=1e-6)
    assert volume_of(kept, BODY) < volume_of(tight, BODY)
    floor = THICKNESS - 0.6
    assert min(z for shell in coloured(kept, BODY) for _, _, z in shell.vertices if z > floor - 0.2) == (
        pytest.approx(floor - 0.001, abs=2e-4)
    )


def test_cutouts_are_not_widened(model: Path) -> None:
    png(model, SQUARE)

    tight = on(model, Top_colour_1_finish="cutout")
    kept = on(model, Top_colour_1_finish="cutout", Keep_colour_depth=True)

    assert kept.volume() == pytest.approx(tight.volume(), rel=1e-6)


# Greys from a fine-detail upload: neighbouring pixels cross both band limits, giving very short, sharp edges.
FINE_DETAIL = (
    (83, 38, 75, 73, 90, 59, 102, 82, 68),
    (50, 64, 75, 73, 36, 37, 115, 60, 66),
    (37, 46, 44, 43, 36, 36, 54, 46, 43),
)


def test_fine_detail_keeps_neighbouring_colours_apart(model: Path) -> None:
    page = Image.new("L", (640, 369), 255)
    for corner in ((0, 0), (637, 0), (0, 366), (637, 366)):
        page.paste(0, (*corner, corner[0] + 3, corner[1] + 3))
    for row, greys in enumerate(FINE_DETAIL):
        for column, grey in enumerate(greys):
            page.putpixel((41 + column, 241 + row), grey)
    # A plain patch of the second band, so that both colours exist whatever happens to the slivers.
    page.paste(90, (300, 150, 340, 190))
    page.save(model.with_name("default.png"))

    mesh = build(
        model,
        Coin="gbp_1",
        Artwork_faces="top",
        Keep_colour_depth=True,
        Top_colours_from="bands",
        Top_colour_2_depth=-1.4,
    )

    assert space(mesh, INK, RED, 2.5) >= KEPT - 0.003
