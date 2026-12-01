"""Guards on the work a render does, since MakerWorld abandons renders that take too long."""

from pathlib import Path

from openscad_testkit import read_3mf, render
from PIL import Image, ImageDraw


def rings(model: Path) -> None:
    """Concentric rings on a 640 px canvas, the size of artwork the budget is about."""
    image = Image.new("L", (640, 640), 255)
    draw = ImageDraw.Draw(image)
    for inset in range(40, 280, 48):
        draw.ellipse((inset, inset, 640 - inset, 640 - inset), outline=0, width=12)
    image.save(model.with_name("default.png"))


# Triangles of the coin with these rings on one face, as measured with the pinned engine.
BASELINE = 107_756


def triangles(model: Path, layout: str) -> int:
    result = render(model, model.with_name("out.3mf"), {"Artwork_faces": layout})
    return sum(len(mesh.triangles) for mesh in read_3mf(result.output))


def test_artwork_stays_within_its_triangle_budget(model: Path) -> None:
    rings(model)

    one = triangles(model, "top")
    two = triangles(model, "both")

    assert one < 1.25 * BASELINE, one
    assert two < 2.1 * one, (one, two)
