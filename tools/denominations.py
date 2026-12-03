"""Render every coin preset with its value on one face and its currency symbol on the other.

Each preset yields one file per finish and per face that carries the value, named
`<preset>-<finish>-value-<face>.3mf`. The finishes are `inlaid` (flush with the face), `sunk` (cut into the
face), `raised` (standing proud, so the coin gets thicker) and `raised-in-pocket` (standing in a pocket
as deep as the work is tall, so the coin keeps its thickness).

    uv run python tools/denominations.py list
    uv run python tools/denominations.py render PRESET OUT_DIR
"""

import argparse
import json
import shutil
import tempfile
from pathlib import Path

from openscad_testkit import Value, render

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "trolley-coin-generator.scad"

# A font the pinned engine ships, so the files come out the same wherever they are rendered.
FONT = "DejaVu Sans:style=Bold"
INK = "#232830"
# How far text sinks into a face or stands above it, in millimetres.
RELIEF = 0.6
TEXT_HEIGHT = 14
# The coin's own rim kept round a pocket, in millimetres: the least the model allows.
POCKET_RIM = 1.2

# Preset id: (value, currency symbol). A coin worth less than one whole unit carries its own small-unit
# sign (the cent sign, p, c) rather than a decimal of the unit.
FACES: dict[str, tuple[str, str]] = {
    "us_25c": ("25", "¢"),
    "cad_1": ("1", "$"),
    "cad_25c": ("25", "¢"),
    "eur_1": ("1", "€"),
    "eur_2": ("2", "€"),
    "eur_50c": ("50", "c"),
    "gbp_1": ("1", "£"),
    "gbp_20p": ("20", "p"),
    "gbp_2": ("2", "£"),
    "chf_1": ("1", "CHF"),
    "chf_2": ("2", "CHF"),
    "pln_1": ("1", "zł"),
    "pln_2": ("2", "zł"),
    "pln_5": ("5", "zł"),
    "sek_5": ("5", "kr"),
    "sek_10": ("10", "kr"),
    "dkk_10": ("10", "kr"),
    "dkk_20": ("20", "kr"),
    "nok_10": ("10", "kr"),
    "nok_20": ("20", "kr"),
    "czk_10": ("10", "Kč"),
    "huf_100": ("100", "Ft"),
    "aud_1": ("1", "$"),
    "aud_2": ("2", "$"),
    "nzd_1": ("1", "$"),
    "nzd_2": ("2", "$"),
    "cny_1": ("1", "¥"),
    "cny_1_1999": ("1", "¥"),
    "hkd_5": ("5", "$"),
    "twd_10": ("10", "$"),
    "krw_100": ("100", "₩"),
    "krw_500": ("500", "₩"),
    "jpy_100": ("100", "¥"),
    "sgd_1": ("1", "$"),
    "myr_50sen": ("50", "sen"),
    "zar_5": ("5", "R"),
    "aed_1": ("1", "AED"),
}

# Finish: (signed depth, how the text is made, extra settings). Negative goes into the face, positive rises.
FINISHES: dict[str, tuple[float, str, dict[str, Value]]] = {
    "inlaid": (-RELIEF, "colour", {}),
    "sunk": (-RELIEF, "cutout", {}),
    "raised": (RELIEF, "colour", {}),
    "raised-in-pocket": (
        RELIEF,
        "colour",
        {"Pocket_faces": "both", "Pocket_shape": "outline", "Pocket_rim": POCKET_RIM},
    ),
}
VALUE_FACES = ("top", "bottom")


def settings(preset: str, finish: str, value_face: str) -> dict[str, Value]:
    """The model settings for one file: the value on `value_face`, the symbol on the other."""
    depth, how, extra = FINISHES[finish]
    value, symbol = FACES[preset]
    words = {value_face: value, "bottom" if value_face == "top" else "top": symbol}
    config: dict[str, Value] = {"Coin": preset}
    config |= extra
    for face, text in words.items():
        prefix = face.capitalize()
        config |= {
            f"{prefix}Font": FONT,
            f"{prefix}_text": text,
            f"{prefix}_text_height": TEXT_HEIGHT,
            f"{prefix}_text_fit": "shrink",
            f"{prefix}_text_colour": INK,
            f"{prefix}_text_finish": how,
            f"{prefix}_text_depth": depth,
        }
    return config


def file_name(preset: str, finish: str, value_face: str) -> str:
    return f"{preset}-{finish}-value-{value_face}.3mf"


def variants(preset: str) -> list[tuple[str, dict[str, Value]]]:
    return [
        (file_name(preset, finish, face), settings(preset, finish, face))
        for finish in FINISHES
        for face in VALUE_FACES
    ]


def render_preset(preset: str, out: Path) -> list[Path]:
    """Render every file for `preset` into `out`, failing on any engine warning."""
    out.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    # The engine sees only the directory beside the model, which a container runtime must be able to mount,
    # so the scratch directory goes inside `out` rather than the system temporary one.
    with tempfile.TemporaryDirectory(dir=out, prefix=".work-") as work:
        scad = Path(shutil.copy(MODEL, Path(work) / MODEL.name))
        for name, config in variants(preset):
            result = render(scad, scad.parent / name, config)
            if result.warnings:
                raise RuntimeError(f"{name}: {result.warnings}")
            written.append(Path(shutil.move(result.output, out / name)))
    return written


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="print the preset ids as a JSON array")
    one = commands.add_parser("render", help="render every file for one preset")
    one.add_argument("preset", choices=sorted(FACES))
    one.add_argument("out", type=Path)
    args = parser.parse_args()
    if args.command == "list":
        print(json.dumps(list(FACES)))
    else:
        for path in render_preset(args.preset, args.out):
            print(path, flush=True)


if __name__ == "__main__":
    main()
