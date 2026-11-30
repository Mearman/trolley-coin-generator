# What the experiments settled

`uv run python spike/run.py` repeats them with the pinned engine. Costs are ratios to the `calibrate` render of the same run on the same machine; the build host was shared, so read them as having a spread of about a factor of two.

## Colour inlays need a gap

An inlay that shares faces with the coin body is merged into one solid on export. Only the outward faces keep the inlay colour: the inlay's floor and side walls are gone, so its depth is lost, both for a face inlay and for one that goes right through. `--enable lazy-union` did not change this with the geometry wrapped in a module.

Cutting the body's pocket 0.001 mm larger than the inlay keeps the inlay as a closed shell with every face in its colour, and the export stays watertight. Whether MakerWorld and the slicer keep the two shells apart is not yet observed there.

## PNG artwork

| Work | Cost ratio |
|---|---|
| One face, one threshold, framed by the whole canvas | 0.8 to 2.0 |
| One face, one threshold, framed by the artwork itself | 0.5 to 0.8 |
| One face, 3 brightness bands | 1.5 to 2.4 |
| One face, 6 brightness bands | 2.1 to 3.4 |

- Framing by the hull of the dark pixels is much cheaper than framing by the canvas, and sizes artwork by what is drawn instead of by its margins. Bands and separate files share one frame made from all their masks, which keeps them registered.
- The same image on both faces costs little more than one face, because the engine reuses the mask.
- One face of 640 px random noise had not finished after more than fifteen times the cost of the calibration render and was stopped. Photographs with fine grain are the risk.
- A threshold mask is cut from a height field whose base sits just under its lightest pixel, so it comes out empty when no pixel is lighter than about the threshold. Artwork needs a background lighter than its darkest-selecting threshold.
- Smooth relief taken straight from the height field cannot be cut cleanly, because its base level depends on the image. Relief is built as brightness bands instead, which matches what a printer can resolve in whole layers.

## SVG layers

`import(layer=...)` selects a named layer. With `center=true` each selection is centred on its own bounds, so layers drift apart. With `center=false` they stay registered with the page origin at its bottom left, but the script cannot ask for the page size, so centring registered layers needs the user to enter it.

## Not yet observed on MakerWorld

These need a signed-in account: whether the two colour shells survive generation and slicing, whether PNG renders finish within MakerWorld's time limit, what size uploads arrive at, and whether SVG layer selection behaves as it does locally.
