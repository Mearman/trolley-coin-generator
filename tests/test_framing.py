"""Artwork is placed and sized by what is drawn, wherever it sits in its image or on its page."""

from collections.abc import Callable
from pathlib import Path

import pytest
from artwork import BODY, INK, coloured, png
from openscad_testkit import Mesh, Value
from PIL import Image, ImageDraw
from test_colours import BLUE, RED, layered_svg
from test_images import COIN, SIDE, on

# A drawing twice as wide as it is tall, so that fitting by the longest side shows.
WIDE = (SIDE, SIDE / 2)
# Half a pixel of these 40 px drawings: a PNG shape's edge moves that much with its threshold and shade.
TOLERANCE = SIDE / 40 / 2
Scene = Callable[[Path], dict[str, Value]]


def off_centre_png(model: Path) -> dict[str, Value]:
    png(model, (5, 8, 44, 27))
    return {}


def off_centre_inverted_png(model: Path) -> dict[str, Value]:
    png(model, (55, 70, 94, 89), paper=0, ink=255)
    return {"Top_invert": True}


def off_centre_bands(model: Path) -> dict[str, Value]:
    image = Image.new("L", (100, 100), 255)
    draw = ImageDraw.Draw(image)
    draw.rectangle((50, 70, 69, 89), fill=0)
    draw.rectangle((70, 70, 89, 89), fill=90)
    image.save(model.with_name("default.png"))
    return {"Top_colours_from": "bands"}


def off_centre_relief(model: Path) -> dict[str, Value]:
    return off_centre_bands(model) | {"Top_colours_from": "relief"}


def off_centre_png_files(model: Path) -> dict[str, Value]:
    png(model, (5, 70, 24, 89))
    png(model, (25, 70, 44, 89), name="second.png")
    return {"Top_colours_from": "files", "Top_colour_2_PNG": "second.png"}


def off_centre_svg(model: Path) -> dict[str, Value]:
    model.with_name("default.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="100mm" height="60mm" viewBox="0 0 100 60">'
        '<rect x="5" y="4" width="40" height="20"/></svg>'
    )
    return {"Top_file_type": "svg"}


def off_centre_svg_layers(model: Path) -> dict[str, Value]:
    layered_svg(model.with_name("default.svg"), ("colour1", 5), ("colour2", 25))
    return {"Top_file_type": "svg", "Top_colours_from": "layers"}


def off_centre_svg_files(model: Path) -> dict[str, Value]:
    layered_svg(model.with_name("default.svg"), ("only", 5))
    layered_svg(model.with_name("second.svg"), ("only", 25))
    return {"Top_file_type": "svg", "Top_colours_from": "files", "Top_colour_2_SVG": "second.svg"}


SCENES: list[Scene] = [
    off_centre_png,
    off_centre_inverted_png,
    off_centre_bands,
    off_centre_relief,
    off_centre_png_files,
    off_centre_svg,
    off_centre_svg_layers,
    off_centre_svg_files,
]


def extent(mesh: Mesh) -> tuple[float, float, float, float]:
    """Width, height and centre of everything that is not the coin's own colour."""
    shells = [shell for colour in (INK, RED, BLUE) for shell in coloured(mesh, colour)]
    points = [point for shell in shells for point in shell.vertices]
    xs, ys = [x for x, _, _ in points], [y for _, y, _ in points]
    return max(xs) - min(xs), max(ys) - min(ys), (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2


@pytest.mark.parametrize("scene", SCENES)
def test_off_centre_artwork_is_centred_and_fills_the_chosen_size(model: Path, scene: Scene) -> None:
    mesh = on(model, **scene(model))

    assert extent(mesh)[:2] == pytest.approx(WIDE, abs=TOLERANCE)
    assert extent(mesh)[2:] == pytest.approx((0, 0), abs=0.03)


def test_off_centre_artwork_moves_from_the_middle_of_the_face(model: Path) -> None:
    defines = off_centre_png(model)

    mesh = on(model, Top_move_right=2, Top_move_up=-1, Top_size=40, **defines)

    assert extent(mesh)[2:] == pytest.approx((2, -1), abs=0.03)


def test_off_centre_artwork_is_centred_on_the_bottom_too(model: Path) -> None:
    off_centre_png(model)

    mesh = on(model, "bottom", Bottom_file_type="png")

    assert extent(mesh) == pytest.approx((*WIDE, 0, 0), abs=0.03)


def test_a_colour_with_nothing_in_it_adds_nothing(model: Path) -> None:
    png(model, (5, 8, 44, 27))
    png(model, name="second.png")

    mesh = on(model, Top_colours_from="files", Top_colour_count=2, Top_colour_2_PNG="second.png")

    assert coloured(mesh, INK)
    assert not coloured(mesh, RED)
    assert len(coloured(mesh, BODY)) == 1
    assert mesh.volume() == pytest.approx(COIN, rel=1e-3)
