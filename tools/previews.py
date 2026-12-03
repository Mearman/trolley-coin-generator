"""Pictures of every coin preset's two faces, and one contact sheet of them all.

uv run python tools/previews.py render PRESET OUT_DIR
uv run python tools/previews.py sheet PICTURES_DIR SHEET.png
"""

import argparse
import shutil
import tempfile
from pathlib import Path

from denominations import FACES, MODEL, settings
from openscad_testkit import render
from PIL import Image, ImageDraw, ImageFont

SIZE = 400
# Looking down at the top face, then up at the bottom one; the engine fits the whole coin in view.
FACES_SEEN = {"front": "0,0,0", "back": "0,180,0"}
COLUMNS = 4
LABEL = 44


def picture_name(preset: str, face: str) -> str:
    return f"{preset}-{face}.png"


def render_previews(preset: str, out: Path) -> list[Path]:
    """Render both faces of `preset` showing its value on the top and its symbol underneath."""
    out.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    with tempfile.TemporaryDirectory(dir=out, prefix=".work-") as work:
        scad = Path(shutil.copy(MODEL, Path(work) / MODEL.name))
        for face, rotation in FACES_SEEN.items():
            extra = (
                "--render", "--imgsize", f"{SIZE},{SIZE}", "--projection", "ortho",
                "--camera", f"0,0,0,{rotation},100", "--autocenter", "--viewall",
                "--colorscheme", "Tomorrow",
            )  # fmt: skip
            result = render(
                scad, scad.parent / picture_name(preset, face), settings(preset, "inlaid", "value-top"), extra
            )
            if result.warnings:
                raise RuntimeError(f"{preset}: {result.warnings}")
            written.append(Path(shutil.move(result.output, out / picture_name(preset, face))))
    return written


def contact_sheet(pictures: Path, sheet: Path) -> None:
    """One image holding every preset's two faces, labelled with the preset id."""
    presets = list(FACES)
    cell_width = SIZE * len(FACES_SEEN)
    rows = -(-len(presets) // COLUMNS)
    page = Image.new("RGB", (COLUMNS * cell_width, rows * (SIZE + LABEL)), "white")
    draw = ImageDraw.Draw(page)
    font = ImageFont.load_default(size=28)
    for n, preset in enumerate(presets):
        x, y = (n % COLUMNS) * cell_width, (n // COLUMNS) * (SIZE + LABEL)
        for k, face in enumerate(FACES_SEEN):
            picture = Image.open(pictures / picture_name(preset, face)).convert("RGB")
            page.paste(picture.resize((SIZE, SIZE)), (x + k * SIZE, y))
        draw.text((x + cell_width // 2, y + SIZE + 6), preset, fill="black", font=font, anchor="ma")
    sheet.parent.mkdir(parents=True, exist_ok=True)
    page.save(sheet)


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    commands = parser.add_subparsers(dest="command", required=True)
    one = commands.add_parser("render", help="render both faces of one preset")
    one.add_argument("preset", choices=sorted(FACES))
    one.add_argument("out", type=Path)
    every = commands.add_parser("sheet", help="join every preset's pictures into one image")
    every.add_argument("pictures", type=Path)
    every.add_argument("sheet", type=Path)
    args = parser.parse_args()
    if args.command == "render":
        for path in render_previews(args.preset, args.out):
            print(path, flush=True)
    else:
        contact_sheet(args.pictures, args.sheet)


if __name__ == "__main__":
    main()
