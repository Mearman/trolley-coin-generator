# Trolley Coin Generator

A customisable shopping trolley (cart) coin, written in OpenSCAD for MakerWorld's Parametric Model Maker. It is for people who print their own trolley coins: pick a real coin or enter your own, add holes and pockets, and put your own artwork and text on it.

## What it can do

- **Coins:** presets for coins from many countries, with their real outlines where they are not round, such as the 12-sided UK pound and the 7-sided 20p. [Sizes and sources](docs/coin-sources.md). Or enter your own: round, polygon, curve of constant width, or an SVG outline.
- **Cutouts:** a round or coin-shaped centre hole, a pocket on either or both faces, and a keyring hole.
- **Artwork:** a PNG or SVG on the top, the bottom, both or right through, in another colour or cut out. Several colours or depths come from PNG brightness bands, PNG depth by shade, SVG layers or one file per colour.
- **Text:** straight or curved along the rim, on either face.

## Use it

### Prerequisites

Either a current [OpenSCAD development snapshot](https://openscad.org/downloads.html#snapshots), or [Docker](https://docs.docker.com/get-started/get-docker/), installed and running.

### Install

```bash
git clone https://github.com/Mearman/trolley-coin-generator.git
cd trolley-coin-generator
```

### A first coin

With Docker, from the repository folder:

```bash
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/work" -w /work openscad/openscad:dev.2025-09-22 \
  openscad --backend Manifold -o coin.3mf -D 'coin="eur_1"' -D 'top_text="HELLO"' -D 'top_font="DejaVu Sans:style=Bold"' trolley-coin-generator.scad
```

This writes `coin.3mf`, a 1 euro sized coin with `HELLO` in a second colour. The engine in this image has only the DejaVu fonts.

With the OpenSCAD application, open `trolley-coin-generator.scad`, show the Customizer from the Window menu, choose your options, render and export a 3MF.

### Artwork files

Put PNG or SVG files beside the model and name them in the `top_png` or `top_svg` settings (the defaults are `default.png` and `default.svg`), then choose the faces with `image_layout`.

- PNG: dark shapes on a white background. Transparency is ignored, so flatten onto white first. An image needs both darker and lighter pixels than the threshold, or nothing is selected.
- SVG: filled shapes (convert strokes to paths). Fill colours are not read.
- Several colours from SVG: name layers `colour1`, `colour2` and `colour3`, or use one file per colour with the same page size, and enter that page width and height.

## Limits

- Not yet tried on MakerWorld itself: see the [publishing checklist](docs/makerworld.md).
- Large or grainy images, and several brightness bands, take much longer to render and may exceed MakerWorld's time limit.
- Cutting artwork or text right through drops enclosed islands, such as the middle of an `O`.
- Curved text estimates letter widths; adjust the spacing by eye.
- With an uploaded SVG outline the keyring hole is placed from the diameter you enter, so check it sits inside the shape.

## Development

Tests need [uv](https://docs.astral.sh/uv/getting-started/installation/) and Docker; they render with the pinned engine named in [`tests/openscad.py`](tests/openscad.py).

```bash
uv sync
uv run pytest
```

## Help

Open an [issue](https://github.com/Mearman/trolley-coin-generator/issues). A caliper measurement of a coin that does not fit is especially welcome.

## Licence

[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](LICENSE).
