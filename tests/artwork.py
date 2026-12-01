"""Small images made for the tests, and helpers that read coloured inlays out of a render."""

from pathlib import Path

from openscad_testkit import Mesh
from PIL import Image, ImageDraw

BODY = "#C0C0C0"
INK = "#000000"
Box = tuple[int, int, int, int]


def png(model: Path, *boxes: Box, name: str = "default.png", paper: int = 255, ink: int = 0) -> None:
    """Write a 100 px square image with filled rectangles; box edges are inclusive pixel numbers."""
    image = Image.new("L", (100, 100), paper)
    draw = ImageDraw.Draw(image)
    for box in boxes:
        draw.rectangle(box, fill=ink)
    image.save(model.with_name(name))


def svg(model: Path, width: int, height: int, name: str = "default.svg") -> None:
    model.with_name(name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" '
        f'viewBox="0 0 {width} {height}"><rect width="{width}" height="{height}"/></svg>'
    )


def coloured(mesh: Mesh, colour: str) -> list[Mesh]:
    """The shells of one colour. Every shell must be a single colour, or an inlay has merged with the body."""
    found = []
    for shell in mesh.shells():
        colours = {value[:7].upper() for value in shell.colours if value is not None}
        assert len(colours) == 1, f"a shell mixes colours {colours}"
        if colours == {colour}:
            found.append(shell)
    return found


def volume_of(mesh: Mesh, colour: str) -> float:
    return sum(shell.volume() for shell in coloured(mesh, colour))
