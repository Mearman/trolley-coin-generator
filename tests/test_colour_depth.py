"""The space left around coloured shapes so that a slicer keeps their depth, measured on cross-sections."""

from collections.abc import Callable
from pathlib import Path

import pytest
from artwork import BODY, INK, coloured, png, volume_of
from openscad_testkit import Mesh, Value
from PIL import Image
from test_colours import RED, shades
from test_cutouts import THICKNESS
from test_images import SQUARE, on
from test_outlines import build

# Bambu Studio joins outlines closer than twice the `slice_closing_radius` its print profile sets.
JOINED_BELOW = 2 * 0.049
# The space the model promises around a shape whose depth is to be kept.
KEPT = 0.13
Point = tuple[float, float]
Segment = tuple[Point, Point]


def section(mesh: Mesh, colour: str, z: float) -> list[Segment]:
    """The outline of every shell of one colour where it crosses the height `z`."""
    segments: list[Segment] = []
    for shell in coloured(mesh, colour):
        for triangle in shell.triangles:
            corners = [shell.vertices[i] for i in triangle]
            crossings: list[Point] = []
            for (x1, y1, z1), (x2, y2, z2) in zip(corners, corners[1:] + corners[:1], strict=True):
                if (z1 - z) * (z2 - z) < 0:
                    along = (z - z1) / (z2 - z1)
                    crossings.append((x1 + along * (x2 - x1), y1 + along * (y2 - y1)))
            if len(crossings) == 2:
                segments.append((crossings[0], crossings[1]))
    return segments


def to_segment(point: Point, segment: Segment) -> float:
    (px, py), ((ax, ay), (bx, by)) = point, segment
    dx, dy = bx - ax, by - ay
    squared = dx * dx + dy * dy
    along = 0.0 if squared == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / squared))
    return float(((px - ax - along * dx) ** 2 + (py - ay - along * dy) ** 2) ** 0.5)


# Side of the squares outline segments are filed under, wider than any space the model leaves between colours.
CELL = 2.0


def narrowest_between(first: list[Segment], second: list[Segment]) -> float:
    """The narrowest distance between two sets of outline segments that do not cross, so that ends suffice."""
    best = float("inf")
    for ends, others in ((first, second), (second, first)):
        cells: dict[tuple[int, int], list[Segment]] = {}
        for segment in others:
            (ax, ay), (bx, by) = segment
            for column in range(int(min(ax, bx) // CELL), int(max(ax, bx) // CELL) + 1):
                for row in range(int(min(ay, by) // CELL), int(max(ay, by) // CELL) + 1):
                    cells.setdefault((column, row), []).append(segment)
        for segment in ends:
            for end in segment:
                column, row = int(end[0] // CELL), int(end[1] // CELL)
                for near in ((column + i, row + j) for i in (-1, 0, 1) for j in (-1, 0, 1)):
                    for other in cells.get(near, []):
                        best = min(best, to_segment(end, other))
    # Anything closer than a cell is in a neighbouring one; farther apart, every pair has to be compared.
    if best <= CELL:
        return best
    return min(
        to_segment(end, other)
        for ends, others in ((first, second), (second, first))
        for segment in ends
        for end in segment
        for other in others
    )


def space(mesh: Mesh, first: str, second: str, z: float) -> float:
    """The narrowest distance between two colours at one height."""
    a, b = section(mesh, first, z), section(mesh, second, z)
    assert a and b, f"nothing of {first} or {second} at height {z}"
    return narrowest_between(a, b)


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
    return "top", {"top_mode": "bands"}, [(BODY, INK), (BODY, RED), (INK, RED)], TOP


def overlapping_files(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    png(model, (20, 20, 59, 79))
    png(model, (40, 20, 79, 79), name="second.png")
    return (
        "top",
        {"top_mode": "files", "top_png_2": "second.png"},
        [(BODY, INK), (BODY, RED), (INK, RED)],
        TOP,
    )


def relief(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    shades(model)
    return "top", {"top_mode": "relief", "top_depth": 0.9}, [(BODY, INK)], THICKNESS - 0.45


def text_over_artwork(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    png(model, SQUARE)
    defines: dict[str, Value] = {"top_color": RED, "top_text": "H", "top_text_size": 6}
    return "top", defines, [(BODY, RED), (INK, RED)], TOP


def on_a_recess_floor(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    png(model, SQUARE)
    return "top", {"recess_faces": "top", "recess_depth": 0.5}, [(BODY, INK)], THICKNESS - 0.5 - 0.3


def text_on_through_artwork(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    png(model, SQUARE)
    defines: dict[str, Value] = {"top_color": RED, "bottom_text": "H", "bottom_text_size": 6}
    return "through", defines, [(RED, INK)], BOTTOM


def artwork_beside_through_text(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    png(model, SQUARE)
    defines: dict[str, Value] = {
        "top_color": RED,
        "top_text": "I",
        "top_text_size": 6,
        "top_text_through": True,
    }
    return "top", defines, [(BODY, RED), (INK, RED)], TOP


def text_alone(model: Path) -> tuple[str, dict[str, Value], list[tuple[str, str]], float]:
    return "off", {"top_text": "H", "top_text_size": 6}, [(BODY, INK)], TOP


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

    mesh = on(model, layout, keep_colour_depth=True, **defines)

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

    mesh = on(model, "through", keep_colour_depth=True)

    assert space(mesh, BODY, INK, THICKNESS / 2) < 0.005


def test_text_right_through_stays_joined(model: Path) -> None:
    mesh = on(model, "off", keep_colour_depth=True, top_text="I", top_text_size=8, top_text_through=True)

    assert space(mesh, BODY, INK, THICKNESS / 2) < 0.005


def test_the_space_comes_from_the_coin_and_leaves_depth_and_shape_alone(model: Path) -> None:
    png(model, SQUARE)

    tight = on(model)
    kept = on(model, keep_colour_depth=True)

    assert volume_of(kept, INK) == pytest.approx(volume_of(tight, INK), rel=1e-6)
    assert volume_of(kept, BODY) < volume_of(tight, BODY)
    floor = THICKNESS - 0.6
    assert min(z for shell in coloured(kept, BODY) for _, _, z in shell.vertices if z > floor - 0.2) == (
        pytest.approx(floor - 0.001, abs=2e-4)
    )


def test_cutouts_are_not_widened(model: Path) -> None:
    png(model, SQUARE)

    tight = on(model, top_style="cutout")
    kept = on(model, top_style="cutout", keep_colour_depth=True)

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
        model, coin="gbp_1", image_layout="top", keep_colour_depth=True, top_mode="bands", top_depth_2=1.4
    )

    assert space(mesh, INK, RED, 2.5) >= KEPT - 0.003
