"""Render every coin preset with a value, a currency symbol or a trolley on each face, one 3MF per layout.

Each preset yields one file per finish and per layout, named `<preset>-<finish>-<layout>.3mf`. The finishes
are `inlaid` (flush with the face), `sunk` (cut into the face), `raised` (standing proud, so the coin gets
thicker) and `raised-in-pocket` (standing in a pocket as deep as the work is tall, so the coin keeps its
thickness). The layouts are in `LAYOUTS`: the value with the currency symbol or the trolley opposite it, and
the value, the symbol or the trolley repeated on both faces.

    uv run python tools/denominations.py list
    uv run python tools/denominations.py render PRESET OUT_DIR [--layouts value-both,symbol-both]
"""

import argparse
import json
import shutil
import tempfile
from pathlib import Path

import emoji_font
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

# The settings that put a design in a pocket outlining the coin, as deep as the model finds fit for it.
POCKET: dict[str, Value] = {"Pocket_shape": "outline", "Pocket_rim": POCKET_RIM}

# Finish: (signed depth, how the text is made, extra settings). Negative goes into the face, positive rises.
# `raised-in-pocket` stands in a pocket as deep as the work is tall, so the coin keeps its thickness; plain
# raised work thickens the coin, so there is no such finish. `sunk-floor` is `sunk` with a thin layer of the
# ink colour at the bottom of the recess. The two `through` finishes cut or colour the text right through the
# coin, which shows it on both faces, so they only apply to a layout with one marked face.
FINISHES: dict[str, tuple[float, str, dict[str, Value]]] = {
    "inlaid": (-RELIEF, "colour", {}),
    "sunk": (-RELIEF, "cutout", {}),
    "sunk-floor": (-RELIEF, "cutout", {}),
    "raised-in-pocket": (RELIEF, "colour", POCKET),
    "through-cut": (-RELIEF, "cutout", {"Top_text_right_through": True}),
    "through-colour": (-RELIEF, "colour", {"Top_text_right_through": True}),
}
# Every finish but the raised one has a `<finish>-pocket` twin, its design set in a pocket cut into the face.
# The raised finish only exists in a pocket, so it keeps its own name.
FINISHES |= {
    f"{name}-pocket": (depth, how, extra | POCKET | {"Pocket_depth": RELIEF})
    for name, (depth, how, extra) in list(FINISHES.items())
    if "pocket" not in name
}
THROUGH = tuple(name for name in FINISHES if name.startswith("through"))
# Finishes that leave a thin coloured layer in the text's recess, in the ink colour, and how thick it is.
FLOORED = {"sunk-floor": 0.2, "sunk-floor-pocket": 0.2}

# What a face carries: the preset's value, its currency symbol, the trolley, or nothing.
VALUE, SYMBOL, TROLLEY = "value", "symbol", "trolley"
TROLLEY_GLYPH = "\U0001f6d2"

# Layout name: (top face, bottom face). The name says where the value sits for the mixed layouts; `-one`
# marks the top face only and leaves the bottom plain; `-both` repeats one design on each face, each reading
# correctly; `-straight` repeats it unmirrored, at the same place.
LAYOUTS: dict[str, tuple[str, str | None]] = {
    "value-top": (VALUE, SYMBOL),
    "value-bottom": (SYMBOL, VALUE),
    "value-top-trolley": (VALUE, TROLLEY),
    "value-bottom-trolley": (TROLLEY, VALUE),
    "value-both": (VALUE, VALUE),
    "symbol-both": (SYMBOL, SYMBOL),
    "trolley-both": (TROLLEY, TROLLEY),
    "value-straight": (VALUE, VALUE),
    "symbol-straight": (SYMBOL, SYMBOL),
    "trolley-straight": (TROLLEY, TROLLEY),
    "value-one": (VALUE, None),
    "symbol-one": (SYMBOL, None),
    "trolley-one": (TROLLEY, None),
}


# Layouts whose bottom face is a straight copy of the top at the same place, so it looks reversed from below,
# instead of being mirrored to read correctly.
STRAIGHT = ("value-straight", "symbol-straight", "trolley-straight")


def needs_emoji_font(layout: str) -> bool:
    return TROLLEY in LAYOUTS[layout]


def one_sided(layout: str) -> bool:
    return LAYOUTS[layout][1] is None


def compatible(finish: str, layout: str) -> bool:
    """Text cut or coloured right through shows on both faces, so it needs the bottom face left free."""
    return one_sided(layout) or finish not in THROUGH


def pocket_faces(layout: str, finish: str) -> str | None:
    """Which faces get a pocket for `raised-in-pocket`: those that carry a design."""
    if "pocket" not in finish:
        return None
    top, bottom = LAYOUTS[layout]
    return "both" if bottom is not None else "top"


def settings(preset: str, finish: str, layout: str) -> dict[str, Value]:
    """The model settings for one file: what each face of `preset` carries in `layout`."""
    if not compatible(finish, layout):
        raise ValueError(f"{finish} needs a one-sided layout, not {layout}")
    depth, how, extra = FINISHES[finish]
    value, symbol = FACES[preset]
    text = {VALUE: value, SYMBOL: symbol, TROLLEY: TROLLEY_GLYPH}
    config: dict[str, Value] = {"Coin": preset}
    config |= extra
    if (faces := pocket_faces(layout, finish)) is not None:
        config["Pocket_faces"] = faces
    if layout in STRAIGHT:
        config["Mirror_bottom"] = False
    for prefix, kind in zip(("Top", "Bottom"), LAYOUTS[layout], strict=True):
        if kind is None:
            continue
        if finish in FLOORED:
            config |= {f"{prefix}_text_floor": FLOORED[finish], f"{prefix}_text_floor_colour": INK}
        config |= {
            f"{prefix}Font": emoji_font.FAMILY if kind == TROLLEY else FONT,
            f"{prefix}_text": text[kind],
            f"{prefix}_text_height": TEXT_HEIGHT,
            f"{prefix}_text_fit": "shrink",
            f"{prefix}_text_colour": INK,
            f"{prefix}_text_finish": how,
            f"{prefix}_text_depth": depth,
        }
    return config


def file_name(preset: str, finish: str, layout: str) -> str:
    return f"{preset}-{finish}-{layout}.3mf"


def variants(preset: str, layouts: tuple[str, ...] = tuple(LAYOUTS)) -> list[tuple[str, dict[str, Value]]]:
    return [
        (file_name(preset, finish, layout), settings(preset, finish, layout))
        for finish in FINISHES
        for layout in layouts
        if compatible(finish, layout)
    ]


def render_preset(preset: str, out: Path, layouts: tuple[str, ...] = tuple(LAYOUTS)) -> list[Path]:
    """Render the files of `layouts` for `preset` into `out`, failing on any engine warning.

    A layout with the trolley needs the emoji font. OpenSCAD only loads a font file that a model pulls in with
    `use`, so those files are rendered through a one-line wrapper that does, beside the font and the model;
    without it the engine silently draws a plain box where the trolley should be.
    """
    out.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    # The engine sees only the directory beside the model, which a container runtime must be able to mount,
    # so the scratch directory goes inside `out` rather than the system temporary one.
    with tempfile.TemporaryDirectory(dir=out, prefix=".work-") as work:
        scad = Path(shutil.copy(MODEL, Path(work) / MODEL.name))
        entry = scad
        if any(needs_emoji_font(layout) for layout in layouts):
            shutil.copy(emoji_font.fetch(), scad.parent / "NotoEmoji.ttf")
            entry = scad.parent / "with-emoji-font.scad"
            entry.write_text(f"use <NotoEmoji.ttf>\ninclude <{scad.name}>\n")
        for name, config in variants(preset, layouts):
            result = render(entry, scad.parent / name, config)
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
    one.add_argument("--layouts", default=",".join(LAYOUTS), help="comma-separated layouts to render")
    args = parser.parse_args()
    if args.command == "list":
        print(json.dumps(list(FACES)))
    else:
        chosen = tuple(args.layouts.split(","))
        unknown = [layout for layout in chosen if layout not in LAYOUTS]
        if unknown:
            parser.error(f"unknown layouts: {unknown}")
        for path in render_preset(args.preset, args.out, chosen):
            print(path, flush=True)


if __name__ == "__main__":
    main()
