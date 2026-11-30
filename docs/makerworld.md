# Publishing on MakerWorld

## Before uploading

- Publish as a non-exclusive model under the CC BY-NC-SA licence option. MakerWorld's [exclusive programme](https://makerworld.com/en/exclusive-model-policy) does not allow the model to be shared elsewhere, which a public repository does.
- Upload `trolley-coin-generator.scad` on its own: it needs no other file.
- MakerWorld's [community guidelines](https://makerworld.com/en/community-guidelines) limit sending users off the site, so keep the listing self-contained.

## Checklist on MakerWorld

Behaviour that the local tests cannot show. Record what you see in an issue.

- [ ] The customiser opens, shows each tab, and the font and colour pickers work.
- [ ] A coin with no artwork generates, including the 12-sided pound and the 20p.
- [ ] A PNG uploads and generates on one face, then on both. Note how long it takes and any timeout.
- [ ] Brightness bands and depth by shade generate for the same PNG.
- [ ] A downloaded 3MF opens in the slicer without repair warnings, each colour is its own part, and the coloured shapes keep their depth when sliced.
- [ ] Artwork that goes right through shows its colour on both faces.
- [ ] An SVG uploads; an SVG with layers named `colour1` and `colour2` gives two registered colours.
- [ ] Two upload slots on one face take two different files.
- [ ] What an upload slot does when nothing has been uploaded to it.
- [ ] Whether uploaded PNGs arrive at a different pixel size.

## Listing text

**Customisable shopping trolley coin**

Make a trolley (cart) token that fits your coin slot. Pick a real coin or enter your own size, add a centre hole, a pocket or a keyring hole, and put your own artwork and text on it.

1. Choose your coin under **Coin**.
2. Optionally add holes under **Centre hole**, **Centre recess** and **Keyring hole**.
3. For artwork, choose the faces under **Images**, then under **Top image** choose PNG or SVG as the kind of file and upload it. For several colours also choose how the artwork becomes shapes, and for SVG layers or separate SVG files enter the drawing's page width and height under **Top colours**.
4. For text, type it under **Top text** or **Bottom text**.
5. Generate, download and print.

Artwork tips: use dark shapes on a white background; flatten any transparency onto white first; keep images small and simple, since detailed photographs may time out; an SVG becomes one colour unless its layers are named `colour1` to `colour3`.

Print tips: print flat with 0.2 mm layers or finer; depth shows only in whole layers; print one coin and try it in your trolley before printing a batch.
