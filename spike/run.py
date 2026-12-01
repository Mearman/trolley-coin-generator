"""Run the spike experiments and print what they measured. Usage: uv run python spike/run.py"""

from __future__ import annotations

import json
import random
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).parent.parent / "tests"))

from openscad_testkit import Mesh, Value, read_3mf, render  # noqa: E402

HERE = Path(__file__).parent
WORK = HERE.parent / "build" / "spike"


def line_art(width: int, height: int) -> Image.Image:
    image = Image.new("L", (width, height), 255)
    draw = ImageDraw.Draw(image)
    for k in range(1, 6):
        inset_x, inset_y = k * width // 14, k * height // 14
        draw.ellipse((inset_x, inset_y, width - inset_x, height - inset_y), outline=0, width=width // 60)
    draw.rectangle((width // 3, height // 3, width // 2, height * 2 // 3), fill=90)
    return image


def photo(width: int, height: int) -> Image.Image:
    generator = random.Random(1)
    coarse = Image.frombytes("L", (40, 40), generator.randbytes(1600))
    smooth = coarse.resize((width, height), Image.Resampling.BICUBIC)
    return smooth.filter(ImageFilter.GaussianBlur(2))


def noise(width: int, height: int) -> Image.Image:
    return Image.frombytes("L", (width, height), random.Random(2).randbytes(width * height))


SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
    'width="100mm" height="60mm" viewBox="0 0 100 60">'
    '<g inkscape:groupmode="layer" inkscape:label="colour1" id="a">'
    '<rect x="10" y="10" width="20" height="20" fill="#f00"/></g>'
    '<g inkscape:groupmode="layer" inkscape:label="colour2" id="b">'
    '<rect x="70" y="30" width="10" height="10" fill="#00f"/></g></svg>'
)


def measure(
    name: str, defines: dict[str, Value], extra: tuple[str, ...] = (), suffix: str = "3mf", repeats: int = 1
) -> list[Mesh]:
    """Run an experiment `repeats` times and report the fastest, the one least disturbed by other work."""
    summary = WORK / f"{name}.json"
    times: list[str] = []
    for _ in range(repeats):
        try:
            result = render(
                WORK / "spike.scad",
                WORK / f"{name}.{suffix}",
                defines,
                ("--summary", "all", "--summary-file", summary.name, *extra),
            )
        except RuntimeError as error:
            print(f"{name}: FAILED {str(error).splitlines()[-1]}")
            return []
        data = json.loads(summary.read_text())
        times.append(str(data.get("time", {}).get("total")))
    meshes = read_3mf(result.output) if suffix == "3mf" else []
    triangles = sum(len(m.triangles) for m in meshes)
    watertight = all(m.is_watertight() for m in meshes)
    print(
        f"{name}: time={min(times, key=int)} runs={times} objects={len(meshes)} triangles={triangles} "
        f"watertight={watertight} warnings={result.warnings[:3]}"
    )
    return meshes


def colour_report(meshes: list[Mesh]) -> None:
    for index, mesh in enumerate(meshes):
        tally: dict[str, int] = {}
        floor = walls = 0
        for triangle, colour in zip(mesh.triangles, mesh.colours, strict=True):
            tally[str(colour)] = tally.get(str(colour), 0) + 1
            points = [mesh.vertices[i] for i in triangle]
            if all(abs(p[2] - 1.53) < 1e-3 and max(abs(p[0]), abs(p[1])) <= 4.02 for p in points):
                floor += 1
            if all(abs(abs(p[0]) - 4) < 0.02 and abs(p[1]) <= 4.02 for p in points):
                walls += 1
        print(
            f"  object {index}: colours={tally} inlay-floor={floor} "
            f"x-walls={walls} volume={mesh.volume():.3f}"
        )


def main() -> None:
    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)
    shutil.copy(HERE / "spike.scad", WORK / "spike.scad")
    (WORK / "layers.svg").write_text(SVG)
    for size in ((640, 640), (1024, 1024), (640, 427)):
        for maker in (line_art, photo, noise):
            maker(*size).save(WORK / f"{maker.__name__}-{size[0]}x{size[1]}.png")
    Image.new("L", (300, 100), 40).save(WORK / "all-dark.png")

    wanted = sys.argv[1:] or ["calibrate", "colour", "svg", "fit", "mask", "profile", "levels"]
    if "calibrate" in wanted:
        measure("calibrate", {"experiment": "calibrate"})
    if "colour" in wanted:
        for experiment in ("inlay", "through"):
            for label, defines, extra in (
                ("union", {}, ()),
                ("gap", {"gap": 0.001}, ()),
                ("lazy", {}, ("--enable", "lazy-union")),
            ):
                colour_report(measure(f"{experiment}-{label}", {"experiment": experiment, **defines}, extra))
    if "svg" in wanted:
        for centred in (True, False):
            for layer in ("colour1", "colour2", "whole"):
                experiment = "whole" if layer == "whole" else "layer"
                for mesh in measure(
                    f"svg-{layer}-{centred}",
                    {"experiment": experiment, "layer_name": layer, "centred": centred},
                ):
                    print(f"  bounds={mesh.bounds()}")
    if "fit" in wanted:
        for mesh in measure("fit-wide", {"experiment": "fit", "image": "line_art-640x427.png"}):
            print(f"  bounds={mesh.bounds()}")
        for image in ("line_art-640x640", "photo-640x640", "all-dark"):
            for experiment in ("full-cut", "full-shadow"):
                for mesh in measure(
                    f"{experiment}-{image}", {"experiment": experiment, "image": f"{image}.png"}
                ):
                    print(f"  bounds={mesh.bounds()} volume={mesh.volume():.0f}")
    # Noise is left out: one 640 px face of it was far from finished after many times the calibration render.
    if "mask" in wanted:
        for kind in ("line_art", "photo"):
            for size in ("640x640", "1024x1024"):
                image = f"{kind}-{size}.png"
                measure(f"mask-{kind}-{size}-1", {"experiment": "mask", "image": image})
                if size == "640x640":
                    measure(
                        f"mask-{kind}-{size}-same2",
                        {"experiment": "mask", "image": image, "image2": image, "faces": 2},
                    )
        measure(
            "mask-two-images",
            {
                "experiment": "mask",
                "image": "line_art-640x640.png",
                "image2": "photo-640x640.png",
                "faces": 2,
            },
        )
    if "profile" in wanted:
        for image in ("line_art-640x640", "photo-640x640"):
            file = f"{image}.png"
            for stage in ("cut", "fit", "fit-ink"):
                measure(
                    f"stage-{stage}-{image}",
                    {"experiment": "stage", "stage": stage, "image": file},
                    repeats=3,
                )
            for faces in (1, 2):
                for experiment in ("mask", "ink-face"):
                    defines: dict[str, Value] = {
                        "experiment": experiment,
                        "image": file,
                        "image2": file,
                        "faces": faces,
                    }
                    measure(f"{experiment}-{faces}-{image}", defines, repeats=3)
    if "levels" in wanted:
        for levels in (3, 6):
            for faces in (1, 2):
                for kind in ("line_art", "photo"):
                    defines = {
                        "experiment": "ink-levels",
                        "levels": levels,
                        "faces": faces,
                        "image": f"{kind}-640x640.png",
                    }
                    measure(f"levels{levels}-faces{faces}-{kind}", defines, repeats=2)


if __name__ == "__main__":
    main()
