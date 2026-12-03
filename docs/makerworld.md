# Publishing on MakerWorld

## Before uploading

- Publish as a non-exclusive model under the CC BY-NC-SA licence option. MakerWorld's [exclusive programme](https://makerworld.com/en/exclusive-model-policy) does not allow the model to be shared elsewhere, which a public repository does.
- Upload `trolley-coin-generator.scad` on its own: it needs no other file.
- MakerWorld's [community guidelines](https://makerworld.com/en/community-guidelines) limit sending users off the site, so keep the listing self-contained.

## Checklist on MakerWorld

Behaviour that the local tests cannot show. Details of what has been seen are in [the experiment results](../spike/RESULTS.md#observed-on-makerworld).

- [x] The customiser opens, shows each tab, and has colour and font fields and upload buttons.
- [x] A coin with no artwork generates (the 12-sided pound).
- [x] The 20p generates.
- [x] A PNG uploads and generates on one face, then on both.
- [x] Brightness bands generate.
- [x] Depth by shade generates.
- [x] A downloaded 3MF slices in Bambu Studio with each coloured shape in its filament.
- [x] With **Keep colour depth** on, coloured shapes keep their depth when sliced. With it off they do not: the slicer's paint depth settings decide it.
- [x] Several colours cut right through come out as separate holes.
- [ ] Raised and outlined artwork generates, and slices with each piece attached to the coin.
- [ ] Artwork that goes right through is coloured all the way. **It is not: only the layers near each face are.**
- [x] An SVG uploads.
- [x] An SVG with layers named `colour1` and `colour2` gives two registered colours.
- [x] Two upload slots on one face take two different files.
- [x] What an upload slot does when nothing has been uploaded to it. **It supplies MakerWorld's sample logo, which then appears on the coin.**
- [x] Artwork drawn off the middle of its image or page comes out centred on the face.
- [ ] Whether uploaded PNGs arrive at a different pixel size. **A wide one is held as a 640 pixel wide copy.**

## Listing text

**Customisable shopping trolley coin**

Make a trolley (cart) token that fits your coin slot. Pick a real coin or enter your own size, add a centre hole, a pocket or a keyring hole, and put your own artwork and text on it.

1. Under **Coin**, choose your coin and its colour.
2. For artwork, set **Artwork faces**, then under **Top artwork** choose PNG or SVG, upload it, and set its colour, finish and depth. A negative depth goes into the face and a positive one raises the artwork; **Top outlines only** draws a line round each shape. Raised work makes the coin thicker unless it sits in a pocket, which is made as deep as the work is tall.
3. For several colours, open **Top: more colours** and set **Top colours from**; separate SVG files need the same page size. To cut each colour through as its own hole, set **Artwork faces** to **Right through the coin** and every colour's finish to **Cut out**.
4. For text, type it under **Top text** or **Bottom text**.
5. Optionally add a hole, pocket or keyring hole under **Holes and pockets**. For a size not listed, choose **Custom coin** as the coin and fill in the **Custom coin** section.
6. Generate, download and print.

Upload a file for every face and colour you choose: an empty upload slot puts MakerWorld's sample logo on the coin.

Artwork tips: the drawing is centred and fitted inside the rim for you, so margins do not matter but stray marks do, and **Top fit** or **Top size** changes how large it is; use dark shapes on a white background; flatten any transparency onto white first; keep images small and simple, since detailed photographs may time out; an SVG becomes one colour unless its layers are named `colour1` to `colour3`.

Print tips: print flat with 0.2 mm layers or finer; depth shows only in whole layers; the slicer chooses how deep colour goes unless **Keep colour depth** is on, which leaves a thin groove around each coloured shape and does not apply to colour right through; print one coin and try it in your trolley before printing a batch.
