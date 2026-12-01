# What the experiments settled

`uv run python spike/run.py` repeats them with the pinned engine. Costs are ratios to the `calibrate` render of the same run on the same machine; the build host was shared, so read them as having a spread of about a factor of two.

## Colour inlays need a gap

An inlay that shares faces with the coin body is merged into one solid on export. Only the outward faces keep the inlay colour: the inlay's floor and side walls are gone, so its depth is lost, both for a face inlay and for one that goes right through. `--enable lazy-union` did not change this with the geometry wrapped in a module.

Cutting the body's pocket 0.001 mm larger than the inlay keeps the inlay as a closed shell with every face in its colour, and the export stays watertight. MakerWorld's export keeps those shells, but the slicer does not take colour depth from them (see below).

## PNG artwork

| Work | Cost ratio |
|---|---|
| One face, one threshold, framed by the whole canvas | 0.8 to 2.0 |
| One face, one threshold, framed by the artwork itself | 0.5 to 0.8 |
| One face, 3 brightness bands | 1.5 to 2.4 |
| One face, 6 brightness bands | 2.1 to 3.4 |

- Framing by the hull of the dark pixels is much cheaper than framing by the canvas, and sizes artwork by what is drawn. That frame alone stays centred on the canvas, so off-centre drawings come out small unless they are also moved to the middle of their own bounds, which the model does with shapes because the engine reports no bounds. Bands and separate files share one frame and one move, made from all their masks, which keeps them registered.
- The same image on both faces costs little more than one face, because the engine reuses the mask.
- One face of 640 px random noise had not finished after more than fifteen times the cost of the calibration render and was stopped. Photographs with fine grain are the risk.
- A threshold mask is cut from a height field whose base sits just under its lightest pixel, so it comes out empty when no pixel is lighter than about the threshold. Artwork needs a background lighter than its darkest-selecting threshold.
- Smooth relief taken straight from the height field cannot be cut cleanly, because its base level depends on the image. Relief is built as brightness bands instead, which matches what a printer can resolve in whole layers.

## SVG layers

`import(layer=...)` selects a named layer. With `center=true` each selection is centred on its own bounds, so layers drift apart. With `center=false` they stay registered with the page origin at its bottom left. The script cannot ask for the page size and does not need it: the layers are centred together on what they draw.

## Observed on MakerWorld

Seen on 2026-11-30 in Parametric Model Maker, with the 3MF sliced by Bambu Studio 02.09.02.62 using the settings the export carries.

- The model loads with its settings tabs, colour fields, font field and upload buttons. A plain coin, one PNG on one face and on both faces, artwork right through, brightness bands, an SVG, one PNG per colour in two upload slots (registered) and curved text all generated. A finely speckled image took several times as long as a simple logo and completed.
- The 3MF holds one object whose triangles are painted per filament. The body and each coloured shape are still separate closed shells, and a shape's shell has the depth set in the model.
- **Bambu Studio takes colour depth from its own settings, not from the model.** `top_color_penetration_layers` was 5 and `bottom_color_penetration_layers` 3 in the export. Copies of one export with the coloured shape 0.2, 0.6 and 1.4 mm deep all sliced to the same five coloured layers. Artwork set to go right through was coloured in the top five and bottom three layers only, with the body colour between.

## Changes that affect colour depth

Edited copies of MakerWorld exports, sliced with the same Bambu Studio version. The coin is 2.8 mm (14 layers of 0.2 mm), with a coloured shape either 1.4 mm deep or right through.

| Copy | 1.4 mm shape, coloured layers | Right through, coloured layers | Wall contact |
|---|---|---|---|
| Each closed shell its own part with its own filament, coloured shells unpainted | top 7 | all 14 | coloured and body walls meet |
| Both penetration settings set to 7 | top 7 | all 14 | coloured and body walls meet |
| Walls of each coloured shell moved 0.15 mm inwards, one object | top 7 | all 14 | an unfilled strip between coloured and body walls |

- Separate parts follow the shapes in the file. The export observed is a single object, and no way was found for the model to ask for parts.
- The penetration settings do not keep the model's depth. They set one paint depth for every coloured shape; the 1.4 mm shape matches only because seven layers is 1.4 mm. Right through needs the top and bottom values together to cover every layer of the coin, so one pair of values cannot suit every coin thickness.
- The wall gap is the one change here that is plain model geometry. Only side walls moved, so a shape with a floor still rests on the body, while a right-through shape has no join to it.

### Width of the wall gap

| Gap in the model | Shape | Coloured layers | Strip between outer walls (median) |
|---|---|---|---|
| 0.06 mm | right through | outer layers only | shapes merged |
| 0.09 mm | right through | outer layers only | shapes merged |
| 0.11 mm | right through | all 14 | 0.14 mm |
| 0.13 mm | right through | all 14 | 0.16 mm |
| 0.15 mm | right through | all 14 | 0.18 mm |
| 0.11 mm | 0.6 mm deep | top 3, as modelled | 0.14 mm |
| 0.15 mm | 0.6 mm deep | top 3, as modelled | 0.18 mm |

The export sets `slice_closing_radius` to 0.049 mm, and the gaps that merged are narrower than twice that. A different value in a print profile would be expected to move the limit. A gap that survives slicing also keeps a shape shallower than the penetration setting at its modelled depth.

## Keep colour depth on MakerWorld

Exports from Parametric Model Maker with `Keep_colour_depth` on, sliced with the same Bambu Studio version, on the 2.8 mm coin.

- One PNG with text over it, 0.6 mm deep: coloured in the top three layers, as modelled.
- Two brightness bands, 0.6 mm and 1.4 mm deep: the colours sliced to three and seven layers, as modelled, and cross-sections held 0.13 mm between the colours and between colour and coin.
- A screenshot uploaded by accident, full of fine detail, with the same two depths and mitred spacing offsets: the two colours exported as one piece in a few places. The pinned engine reproduced the same pieces from the copy of the image that the upload slot held.
- The same upload on both faces with chamfered spacing offsets: no piece mixed colours, cross-sections of both faces held 0.13 mm, and each colour sliced to its modelled depth, the 1.4 mm top band having been reduced to 1.2 mm to keep a floor.
- An upload slot given a PNG 3420 pixels wide held a copy 640 pixels wide.

## Centring on MakerWorld

Exports from Parametric Model Maker, measured from the painted triangles of each 3MF.

- A PNG drawn in one corner of its image, two named SVG layers drawn off the middle of their page, and two off-centre PNGs in two upload slots each came out centred on the face at the chosen size, with the layers and the files registered.
- A dense image on both faces in two brightness bands with `Keep_colour_depth` on was centred on both, and generated about as quickly as with the model that did not centre.
- Depth by shade gave one coloured shape stepped in whole 0.2 mm layers down to the set depth.
- The 20p generated at its width.
- An upload slot left empty supplied MakerWorld's sample logo.

## Cut-through colours on MakerWorld

A PNG logo of three flat colours, uploaded to Parametric Model Maker on the 12-sided pound with `Artwork_faces` right through, brightness bands limited at 22, 55 and 90 percent and every colour cut out, exported as one watertight piece with three separate holes, the walls between them at the set `Gap_between_colours`.

## Not yet observed

Splitting the object into parts with the slicer's own command; whether a listing's print profile can carry the penetration settings; the printed effect of a wall gap; shallower depths as separate parts; and a printed coin.
