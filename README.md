# Trolley Coin Generator

A customisable shopping trolley (cart) coin, written in OpenSCAD for MakerWorld's Parametric Model Maker. It is for people who print their own trolley coins: pick a real coin or enter your own, add holes and pockets, and put your own artwork and text on it.

## What it can do

- **Coins:** presets for coins from many countries, with their real outlines where they are not round, such as the 12-sided UK pound and the 7-sided 20p. [Sizes and sources](docs/coin-sources.md). Or enter your own: round, polygon, curve of constant width, or an SVG outline.
- **Cutouts:** a round or coin-shaped centre hole, a pocket on either or both faces, and a keyring hole.
- **Artwork:** a PNG or SVG on the top, the bottom, both or right through, in another colour or cut out. Several colours or depths come from PNG brightness bands, PNG depth by shade, SVG layers or one file per colour.
- **Text:** straight or curved along the rim, on either face.

## Use it

### On MakerWorld

You need a signed-in [MakerWorld](https://makerworld.com) account. Download [`trolley-coin-generator.scad`](trolley-coin-generator.scad), open [Parametric Model Maker](https://makerworld.com/en/makerlab/parametricModelMaker), choose **Open SCAD File** (under **Creator Portal**) and pick the file. Change the settings, press **Generate**, then **Download**.

The rest of this section runs the model on your own computer.

### Prerequisites

[Git](https://git-scm.com/downloads), and either a current [OpenSCAD development snapshot](https://openscad.org/downloads.html#snapshots) or [Docker](https://docs.docker.com/get-started/get-docker/), installed and running.

### Install

```bash
git clone https://github.com/Mearman/trolley-coin-generator.git
cd trolley-coin-generator
```

### A first coin

With Docker, from the repository folder. The commands are for a POSIX shell (macOS, Linux or WSL), and the first run downloads the engine image.

```bash
docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD:/work" -w /work openscad/openscad:dev.2025-09-22 \
  openscad --backend Manifold -o coin.3mf -D 'Coin="eur_1"' -D 'Top_text="HELLO"' -D 'TopFont="DejaVu Sans:style=Bold"' trolley-coin-generator.scad
```

This writes `coin.3mf`, a 1 euro sized coin with `HELLO` in a second colour. `Coin` takes a code from the Preset column of [sizes and sources](docs/coin-sources.md), or `custom`. The engine in this image has only the DejaVu fonts, so name one for each face that carries text (`TopFont`, `BottomFont`).

With the OpenSCAD application, open `trolley-coin-generator.scad`, show the Customizer from the Window menu, choose **Euro 1** as the coin and type `HELLO` as the top text, then render and export a 3MF.

### Settings

Every setting is declared at the top of [`trolley-coin-generator.scad`](trolley-coin-generator.scad), grouped as in the panel, with its default and the choices or `[min:step:max]` range it accepts. Settings are the same in the Customizer and on the command line, where each is a `-D 'name=value'` option: lengths are millimetres, switches `true` or `false`, and colours and text are quoted, as in `-D 'Coin_colour="#FF8800"'`. MakerWorld shows each name with spaces for underscores, so `Top_colour_1_depth` is **Top colour 1 depth**.

| For | Set |
|---|---|
| Your own coin | `Coin="custom"`, `Custom_shape` (`"round"`, `"polygon"`, `"curve"` or `"svg"`), `Custom_diameter`, `Custom_thickness`, and `Custom_sides`, `Custom_flat_to_flat` or `Custom_outline_SVG` for the shapes that use them |
| A centre hole | `Centre_hole` (`"circle"` or `"outline"`), with `Centre_hole_diameter` or `Centre_hole_ring` |
| A pocket | `Pocket_faces` (`"top"`, `"bottom"` or `"both"`), `Pocket_shape`, `Pocket_depth`, with `Pocket_diameter` or `Pocket_rim` |
| A keyring hole | `Keyring_hole=true`, `Keyring_hole_diameter`, `Keyring_edge_width`, `Keyring_angle` |

### Artwork

Put PNG or SVG files beside the model. The bottom face has the same settings with `Bottom` in place of `Top`.

| Setting | Meaning |
|---|---|
| `Artwork_faces` | Which faces carry artwork: `"off"` (the default), `"top"`, `"bottom"`, `"both"` or `"through"` |
| `Top_file_type` | `"png"` (the default) or `"svg"`; it must be set to `"svg"` for an SVG |
| `Top_PNG`, `Top_SVG` | File names, `default.png` and `default.svg` unless changed |
| `Top_colour_1_finish` | `"colour"` (the default) or `"cutout"` |
| `Top_colour_1_depth` | Millimetres: negative (-0.6 unless changed) goes into the face, positive rises above it |
| `Top_colour_1` | Filament colour |
| `Top_outlines_only` | Draw a line of `Outline_width` round each colour instead of filling it |
| `Top_fit`, `Top_size`, `Top_move_right`, `Top_move_up` | How the artwork is scaled, its size as a percentage of the largest that fits, and its position in millimetres. Fitting inside the rim scales the artwork until its farthest point meets the rim, so nothing is cropped; fitting across makes the longest side span the space inside the rim, which can crop the corners of a wide or tall picture |
| `Top_threshold`, `Top_invert` | PNG only: how dark a pixel must be to count, as a percentage (50 unless changed), or use the light pixels instead |
| `Bottom_file_type` | `"same"` (the default) reuses the top artwork on the bottom, keeping the bottom's own finish, depth and colour |

A sample star on the top, from the repository folder:

```bash
cp examples/star.svg default.svg
docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD:/work" -w /work openscad/openscad:dev.2025-09-22 \
  openscad --backend Manifold -o star.3mf -D 'Artwork_faces="top"' -D 'Top_file_type="svg"' trolley-coin-generator.scad
```

For your own PNG, save it as `default.png` and leave out `Top_file_type`. Check the output for `WARNING` lines: a missing file gives a warning and a plain coin.

- PNG: dark shapes on a white background. Transparency is ignored, so flatten onto white first. An image needs both darker and lighter pixels than the threshold, or nothing is selected.
- SVG: filled shapes (convert strokes to paths). Fill colours are not read.
- Artwork is centred and sized by what is drawn, so margins in the file make no difference. A stray mark counts as part of the drawing.

### Several colours or depths

Set `Top_colours_from`, then give each colour its own `Top_colour_1_finish`, `Top_colour_1_depth` and `Top_colour_1`, with `_2` or `_3` on the end for the second and third. `Top_colour_count` says how many (2 unless changed).

| `Top_colours_from` | Needs | Also set |
|---|---|---|
| `"bands"` | PNG | `Top_colour_1_limit` to `Top_colour_3_limit`: rising darkness limits |
| `"relief"` | PNG | `Top_shade_steps` and `Top_colour_1_depth`; darker is deeper, or higher when the depth is positive |
| `"layers"` | SVG with layers named `colour1` to `colour3` | |
| `"files"` with PNG | `Top_PNG`, `Top_colour_2_PNG`, `Top_colour_3_PNG`, all the same pixel size | |
| `"files"` with SVG | `Top_SVG`, `Top_colour_2_SVG`, `Top_colour_3_SVG`, all with the same page size | |

### A hole for each colour

With `Artwork_faces` set to `"through"`, give each colour the `"cutout"` finish to cut it right through as its own hole. `Gap_between_colours` (0.8 mm unless changed) of coin is left where two colours meet; it is taken from the higher-numbered colour, so the outer edge keeps its drawn shape. Use `Top_colours_from` `"bands"` for a PNG, with `Top_colour_1_limit` to `Top_colour_3_limit` set so that each of your colours falls below its own limit and the background above the last, or `"layers"` or `"files"` for an SVG. Colours are told apart by brightness, and an SVG's fill colours are not read.

A colour completely surrounded by another comes loose, as does any part of the coin that a hole surrounds.

### Raised artwork and outlines

The sign of each depth chooses the direction: negative goes into the face, as a flush inlay (`"colour"`) or a pocket (`"cutout"`), and positive raises the colour above the face. Text follows the same rule. This works on one face or both, and `Top_outlines_only` turns each colour's area into a line round it.

- Two neighbouring colours that are both raised, or both cut out, keep `Gap_between_colours` of the coin between them so that each reads as its own piece. Set it to `0` to let them meet.
- Outlines share the line along a boundary. They can be inlaid, sunk as grooves or raised, but not cut right through, which would free the colours.
- Raised artwork adds to the coin's thickness, so check that it still fits your trolley. Raised work inside a pocket does not: the pocket is made as deep as the tallest raised artwork or text in it, so the work ends level with the face and the coin keeps its thickness (`Pocket_depth` then applies only to a pocket with nothing raised in it).
- On the bottom face, raised artwork would be the only part touching the print bed. Use a pocket or sink the bottom artwork instead.

### Text

`Top_text` and `Top_text_line_2` hold the lines; `Top_text_shape` is `"line"`, `"arc_top"` or `"arc_bottom"`, and `TopFont` names the font. `Top_text_height` and `Top_text_fit` (`"shrink"` makes straight text too long for the face smaller until it fits, `"fixed"` keeps the height and lets the rim crop it; curved text is always the height set), `Top_text_colour`, `Top_text_finish`, `Top_text_depth`, `Top_letter_spacing`, `Top_text_move_right`, `Top_text_move_up` and `Top_text_turn` (degrees) style and place it.

### Colour depth

Turn on `Keep_colour_depth` (**Keep colour depth** under **Fine tuning**, off unless changed) to print coloured artwork and text at their set depth. It leaves a narrow groove around every such shape. Beside the coin colour the shape keeps its drawn size. Where two coloured shapes meet, the higher-numbered colour is trimmed to make the groove, and artwork is trimmed around text.

It has no effect on colour that goes right through, which would come loose: that prints in the outer layers of each face with the coin colour between. To colour the whole thickness, split the object into parts in your slicer and give each part its filament.

## Limits

- **In Bambu Studio, MakerWorld's 3MF does not keep the depth of coloured shapes unless you ask it to.** The colour is painted onto the surface and the slicer decides how many layers it goes down (5 from the top and 3 from the bottom with the exported settings). Both faces still show the colour. [`Keep_colour_depth`](#colour-depth) changes this for shapes with a floor. Cutouts are shapes in the model itself.
- On MakerWorld, an upload slot left empty puts MakerWorld's sample logo on the coin. What else has been checked there is in the [publishing checklist](docs/makerworld.md).
- Large or grainy images, and several brightness bands, take much longer to render and may exceed MakerWorld's time limit.
- Cutting artwork or text right through removes the pieces of coin it would leave floating, such as the middle of an `O` or the cells of a grid, so each such design becomes one open window. Turn `Cull_loose_pieces` off to keep them as loose pieces.
- Curved text estimates letter widths; adjust `Top_letter_spacing` or `Bottom_letter_spacing` by eye.
- With an uploaded SVG outline the keyring hole is placed from the diameter you enter, so check it sits inside the shape.

## Development

Tests need [uv](https://docs.astral.sh/uv/getting-started/installation/) and Docker; they render with the engine pinned by [openscad-testkit](https://github.com/Mearman/openscad-testkit).

```bash
uv sync
uv run pytest
```

### Denomination files

`tools/denominations.py` renders every coin preset with a value, a currency symbol or a trolley on each face, one `.3mf` per finish and per layout. The finishes are `inlaid`, `sunk`, `sunk-floor` (`sunk` with a 0.2 mm layer of the ink colour at the bottom of the recess, set by `Top_text_floor` and `Top_text_floor_colour`), `raised-in-pocket` (raised work standing in a pocket as deep as it is tall, so the coin keeps its thickness), `through-cut` and `through-colour` (the design cut or coloured right through the coin, so it shows on both faces, mirrored on the back as a hole is). Every finish except the raised one also comes with a pocket, named `<finish>-pocket` (such as `sunk-pocket`), where the design sits in a pocket the shape of the coin cut into each marked face. The layouts are `value-top` and `value-bottom` (the value on that face, the currency symbol opposite), `value-top-trolley` and `value-bottom-trolley` (the trolley opposite the value), `value-both`, `symbol-both` and `trolley-both` (the same design on both faces, each reading correctly), `value-straight`, `symbol-straight` and `trolley-straight` (the same design at the same place on both faces, unmirrored, so it looks reversed from below; the model's `Mirror_bottom` setting), and `value-one`, `symbol-one` and `trolley-one` (the top face only, the bottom left plain). The through finishes only apply to the one-sided layouts. A coin worth less than one whole unit carries its own small-unit sign, such as the cent sign or `p`.

```bash
uv run python tools/denominations.py list
uv run python tools/denominations.py render gbp_1 out/gbp_1 --layouts value-both,trolley-both
```

The trolley is drawn from the Noto Emoji font (SIL Open Font Licence), fetched at a pinned revision and checked by hash the first time a trolley layout is rendered; it is never committed. MakerWorld lists the same font as `Noto Emoji`, so the trolley can be chosen in the panel's font picker.

The Denominations workflow renders every preset in parallel when the model or the tool changes (or on request) and uploads the files as one `denominations` artifact. Adding a preset to the model needs its value and symbol in the tool's `FACES` table; a test fails until it has them.

### Releases

Every push to `main` runs [semantic-release](https://semantic-release.org), which reads the conventional commits since the last tag: `feat` releases a minor version, `fix`, `perf` and `revert` a patch, and a breaking change a major one; documentation, tests, refactors, build and CI changes release nothing. It tags the commit and creates the GitHub release with generated notes, and commits nothing back.

The release workflow then renders the models and pictures from the tagged commit and attaches them to the release: `trolley-coin-generator.scad`, `denominations.zip` (every `.3mf`, one folder per preset), `pictures.zip` (both faces of every preset) and `contact-sheet.png`. None of them is committed, and the `.gitignore` keeps `.3mf` files out. To attach them to an existing release, run the workflow by hand with its tag.

## Help

Open an [issue](https://github.com/Mearman/trolley-coin-generator/issues). A caliper measurement of a coin that does not fit is especially welcome.

## Licence

[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](LICENSE).
