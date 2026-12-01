"""Artwork with several colours or depths: brightness bands, depth by shade, SVG layers and separate files."""

from pathlib import Path

import pytest
from artwork import BODY, INK, coloured, png, volume_of
from openscad_testkit import Mesh, Value
from PIL import Image, ImageDraw
from test_images import COIN, SIDE, on

RED, BLUE = "#FF0000", "#0000FF"


def shades(model: Path) -> None:
    """Three equal vertical stripes, black, dark grey and light grey, filling the middle of a white image."""
    image = Image.new("L", (100, 100), 255)
    draw = ImageDraw.Draw(image)
    for index, shade in enumerate((0, 90, 160)):
        draw.rectangle((20 + 20 * index, 20, 39 + 20 * index, 79), fill=shade)
    image.save(model.with_name("default.png"))


def centre_x(mesh: Mesh, colour: str) -> float:
    xs = [x for shell in coloured(mesh, colour) for x, _, _ in shell.vertices]
    return (min(xs) + max(xs)) / 2


def lowest(mesh: Mesh, colour: str) -> float:
    return min(z for shell in coloured(mesh, colour) for _, _, z in shell.vertices)


def test_bands_give_each_brightness_its_own_colour_and_depth(model: Path) -> None:
    shades(model)

    mesh = on(
        model,
        Top_colours_from="bands",
        Top_colour_count=3,
        Top_colour_1_depth=-0.8,
        Top_colour_2_depth=-0.6,
        Top_colour_3_depth=-0.4,
    )

    third = SIDE**2 / 3
    for colour, depth in ((INK, 0.8), (RED, 0.6), (BLUE, 0.4)):
        assert volume_of(mesh, colour) == pytest.approx(third * depth, rel=0.04), colour
        assert lowest(mesh, colour) == pytest.approx(2.33 - depth, abs=1e-3)
    assert centre_x(mesh, INK) < centre_x(mesh, RED) < centre_x(mesh, BLUE)


def test_a_band_can_be_a_cutout_beside_coloured_ones(model: Path) -> None:
    shades(model)

    mesh = on(model, Top_colours_from="bands", Top_colour_count=2, Top_colour_2_finish="cutout")

    # Two stripes are drawn, so the artwork is two thirds as wide as it is tall.
    stripe = SIDE**2 / 3
    assert volume_of(mesh, INK) == pytest.approx(stripe * 0.6, rel=0.04)
    assert not coloured(mesh, RED)
    assert volume_of(mesh, BODY) == pytest.approx(COIN - 2 * stripe * 0.6, rel=3e-3)


def test_band_percentages_must_rise(model: Path) -> None:
    shades(model)

    with pytest.raises(RuntimeError, match="must rise"):
        on(model, Top_colours_from="bands", Top_colour_1_limit=60)


def test_relief_cuts_darker_shades_deeper(model: Path) -> None:
    shades(model)

    mesh = on(
        model,
        Top_colours_from="relief",
        Top_shade_steps=3,
        Top_colour_1_depth=-0.9,
        Top_colour_1_finish="cutout",
    )

    # Black reaches every step, dark grey two of them and light grey one.
    removed = SIDE**2 / 3 * (0.9 + 0.6 + 0.3)
    assert mesh.volume() == pytest.approx(COIN - removed, rel=3e-3)
    floors = sorted({round(z, 2) for _, _, z in mesh.vertices} - {0.0, 2.33})
    assert floors == [1.43, 1.73, 2.03]


def test_relief_can_be_filled_with_one_colour(model: Path) -> None:
    shades(model)

    mesh = on(model, Top_colours_from="relief", Top_shade_steps=3, Top_colour_1_depth=-0.9)

    assert volume_of(mesh, INK) == pytest.approx(SIDE**2 / 3 * 1.8, rel=0.04)


def layered_svg(path: Path, *layers: tuple[str, int]) -> None:
    """A 100 x 60 page with a 20 x 20 square per layer, each at its own x position."""
    groups = "".join(
        f'<g inkscape:groupmode="layer" inkscape:label="{name}" id="{name}">'
        f'<rect x="{x}" y="20" width="20" height="20"/></g>'
        for name, x in layers
    )
    path.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
        f'width="100mm" height="60mm" viewBox="0 0 100 60">{groups}</svg>'
    )


def on_page(model: Path, **defines: Value) -> Mesh:
    return on(model, "top", Top_file_type="svg", **defines)


def assert_two_registered_squares(mesh: Mesh) -> None:
    # The squares span x 20 to 80 on the page, so 60 units become the artwork's side.
    scale = SIDE / 60
    for colour, centre in ((INK, -20 * scale), (RED, 20 * scale)):
        assert volume_of(mesh, colour) == pytest.approx((20 * scale) ** 2 * 0.6, rel=0.01)
        assert centre_x(mesh, colour) == pytest.approx(centre, abs=0.02)


def test_svg_layers_stay_registered(model: Path) -> None:
    layered_svg(model.with_name("default.svg"), ("colour1", 20), ("colour2", 60))

    assert_two_registered_squares(on_page(model, Top_colours_from="layers"))


def test_one_svg_per_colour_stays_registered(model: Path) -> None:
    layered_svg(model.with_name("default.svg"), ("only", 20))
    layered_svg(model.with_name("second.svg"), ("only", 60))

    mesh = on_page(model, Top_colours_from="files", Top_colour_2_SVG="second.svg")

    assert_two_registered_squares(mesh)


def test_one_png_per_colour_stays_registered(model: Path) -> None:
    png(model, (20, 40, 39, 59))
    png(model, (60, 40, 79, 59), name="second.png")

    mesh = on(model, Top_colours_from="files", Top_colour_2_PNG="second.png")

    assert centre_x(mesh, INK) == pytest.approx(-centre_x(mesh, RED), abs=0.05)
    assert volume_of(mesh, INK) == pytest.approx(volume_of(mesh, RED), rel=0.02)


def test_overlapping_colours_go_to_the_lower_number(model: Path) -> None:
    png(model, (20, 20, 59, 79))
    png(model, (40, 20, 79, 79), name="second.png")

    mesh = on(model, Top_colours_from="files", Top_colour_2_PNG="second.png")

    assert volume_of(mesh, INK) == pytest.approx(2 * volume_of(mesh, RED), rel=0.04)


def test_each_face_chooses_its_own_mode(model: Path) -> None:
    shades(model)

    mesh = on(model, "both", Top_colours_from="bands", Bottom_file_type="png", Bottom_colour_1="#00FF00")

    assert coloured(mesh, RED)
    assert volume_of(mesh, "#00FF00") > 0


@pytest.mark.parametrize(
    ("source", "mode", "reason"),
    [("svg", "bands", "need a PNG"), ("svg", "relief", "need a PNG"), ("png", "layers", "need an SVG")],
)
def test_a_mode_the_file_cannot_serve_is_refused(model: Path, source: str, mode: str, reason: str) -> None:
    with pytest.raises(RuntimeError, match=reason):
        on(model, Top_file_type=source, Top_colours_from=mode)
