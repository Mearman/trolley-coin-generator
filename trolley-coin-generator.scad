// Trolley Coin Generator, https://github.com/Mearman/trolley-coin-generator
// Licensed CC BY-NC-SA 4.0. Dimensions are millimetres; sources are listed in docs/coin-sources.md.

/* [Coin] */
// The coin to match
Coin = "gbp_1"; // [us_25c:US quarter, cad_1:Canada 1 dollar, cad_25c:Canada 25 cents, eur_1:Euro 1, eur_2:Euro 2, eur_50c:Euro 50 cent, gbp_1:UK 1 pound, gbp_20p:UK 20 pence, gbp_2:UK 2 pounds, chf_1:Swiss 1 franc, chf_2:Swiss 2 francs, pln_1:Poland 1 zloty, pln_2:Poland 2 zlote, pln_5:Poland 5 zlotych, sek_5:Sweden 5 kronor, sek_10:Sweden 10 kronor, dkk_10:Denmark 10 kroner, dkk_20:Denmark 20 kroner, nok_10:Norway 10 kroner, nok_20:Norway 20 kroner, czk_10:Czech 10 korun, huf_100:Hungary 100 forint, aud_1:Australia 1 dollar, aud_2:Australia 2 dollars, nzd_1:New Zealand 1 dollar, nzd_2:New Zealand 2 dollars, cny_1:China 1 yuan (2019), cny_1_1999:China 1 yuan (1999), hkd_5:Hong Kong 5 dollars, twd_10:Taiwan 10 dollars, krw_100:Korea 100 won, krw_500:Korea 500 won, jpy_100:Japan 100 yen, sgd_1:Singapore 1 dollar, myr_50sen:Malaysia 50 sen, zar_5:South Africa 5 rand, aed_1:UAE 1 dirham, custom:Custom coin]

// Main filament
Coin_colour = "#C0C0C0"; // color

// Then add it below
Artwork_faces = "off"; // [off:No artwork, top:Top, bottom:Bottom, both:Both faces, through:Right through the coin]

// So it reads from below
Mirror_bottom = true;

/* [Top artwork] */
// Kind you upload
Top_file_type = "png"; // [png:PNG, svg:SVG]

// PNG artwork: dark shapes on an opaque light background (also the first file when using one file per colour)

// Dark shapes on white
Top_PNG = "default.png";

// SVG artwork made of filled shapes (also the first file when using one file per colour)

// Filled shapes
Top_SVG = "default.svg";

// Filament
Top_colour_1 = "#000000"; // color

// Print or cut
Top_colour_1_finish = "colour"; // [colour:Coloured, cutout:Cut out]

// Colour 1: negative goes into the face, positive rises above it (the furthest step in relief)

// - sinks, + raises
Top_colour_1_depth = -0.6; // [-2:0.1:2]

// Inside: the artwork is scaled until its farthest point meets the rim, so nothing is cropped whatever its shape. Across: its longest side spans the space inside the rim, and the corners of a wide or tall picture may be cropped.

// How to fit it
Top_fit = "inside"; // [inside:Whole artwork inside the rim, across:Longest side across the face]

// Size of the artwork as a percentage of what the fit above allows, so 100 is as large as it goes

// % of the largest
Top_size = 100; // [10:1:150]

// Millimetres
Top_move_right = 0; // [-12:0.1:12]

// Millimetres
Top_move_up = 0; // [-12:0.1:12]

// How dark a PNG pixel must be to belong to the shape, in percent

// One colour: darkness %
Top_threshold = 50; // [1:1:99]

// PNG: use light areas
Top_invert = false;

// Lines, not fills
Top_outlines_only = false;

/* [Top: more colours] */
// How to split them
Top_colours_from = "single"; // [single:One colour, bands:Brightness of a PNG, relief:Depth by shade of a PNG, layers:SVG layers colour1 to colour3, files:One file per colour]

// For several colours
Top_colour_count = 2; // [1:1:3]

// Brightness bands: pixels darker than this percentage take colour 1

// PNG darker than %
Top_colour_1_limit = 25; // [1:1:97]

// Filament
Top_colour_2 = "#FF0000"; // color

// Print or cut
Top_colour_2_finish = "colour"; // [colour:Coloured, cutout:Cut out]

// - sinks, + raises
Top_colour_2_depth = -0.6; // [-2:0.1:2]

// Pixels darker than this, and not already taken, take colour 2

// PNG darker than %
Top_colour_2_limit = 50; // [2:1:98]

// Second PNG when using one file per colour; make every file the same pixel size

// Same pixel size
Top_colour_2_PNG = "default.png";

// Second SVG when using one file per colour; give every file the same page size

// Same page size
Top_colour_2_SVG = "default.svg";

// Filament
Top_colour_3 = "#0000FF"; // color

// Print or cut
Top_colour_3_finish = "colour"; // [colour:Coloured, cutout:Cut out]

// - sinks, + raises
Top_colour_3_depth = -0.6; // [-2:0.1:2]

// Pixels darker than this, and not already taken, take colour 3

// PNG darker than %
Top_colour_3_limit = 75; // [3:1:99]

// Same pixel size
Top_colour_3_PNG = "default.png";

// Same page size
Top_colour_3_SVG = "default.svg";

// Depth by shade: number of depth steps, each ideally at least one print layer

// Depth by shade
Top_shade_steps = 3; // [2:1:6]

/* [Bottom artwork] */
// Kind you upload
Bottom_file_type = "same"; // [same:Same as the top, png:PNG, svg:SVG]

// PNG artwork: dark shapes on an opaque light background (also the first file when using one file per colour)

// Dark shapes on white
Bottom_PNG = "default.png";

// SVG artwork made of filled shapes (also the first file when using one file per colour)

// Filled shapes
Bottom_SVG = "default.svg";

// Filament
Bottom_colour_1 = "#000000"; // color

// Print or cut
Bottom_colour_1_finish = "colour"; // [colour:Coloured, cutout:Cut out]

// Colour 1: negative goes into the face, positive rises above it (the furthest step in relief)

// - sinks, + raises
Bottom_colour_1_depth = -0.6; // [-2:0.1:2]

// Inside: the artwork is scaled until its farthest point meets the rim, so nothing is cropped whatever its shape. Across: its longest side spans the space inside the rim, and the corners of a wide or tall picture may be cropped.

// How to fit it
Bottom_fit = "inside"; // [inside:Whole artwork inside the rim, across:Longest side across the face]

// Size of the artwork as a percentage of what the fit above allows, so 100 is as large as it goes

// % of the largest
Bottom_size = 100; // [10:1:150]

// Millimetres
Bottom_move_right = 0; // [-12:0.1:12]

// Millimetres
Bottom_move_up = 0; // [-12:0.1:12]

// How dark a PNG pixel must be to belong to the shape, in percent

// One colour: darkness %
Bottom_threshold = 50; // [1:1:99]

// PNG: use light areas
Bottom_invert = false;

// Lines, not fills
Bottom_outlines_only = false;

/* [Bottom: more colours] */
// How to split them
Bottom_colours_from = "single"; // [single:One colour, bands:Brightness of a PNG, relief:Depth by shade of a PNG, layers:SVG layers colour1 to colour3, files:One file per colour]

// For several colours
Bottom_colour_count = 2; // [1:1:3]

// Brightness bands: pixels darker than this percentage take colour 1

// PNG darker than %
Bottom_colour_1_limit = 25; // [1:1:97]

// Filament
Bottom_colour_2 = "#FF0000"; // color

// Print or cut
Bottom_colour_2_finish = "colour"; // [colour:Coloured, cutout:Cut out]

// - sinks, + raises
Bottom_colour_2_depth = -0.6; // [-2:0.1:2]

// Pixels darker than this, and not already taken, take colour 2

// PNG darker than %
Bottom_colour_2_limit = 50; // [2:1:98]

// Second PNG when using one file per colour; make every file the same pixel size

// Same pixel size
Bottom_colour_2_PNG = "default.png";

// Second SVG when using one file per colour; give every file the same page size

// Same page size
Bottom_colour_2_SVG = "default.svg";

// Filament
Bottom_colour_3 = "#0000FF"; // color

// Print or cut
Bottom_colour_3_finish = "colour"; // [colour:Coloured, cutout:Cut out]

// - sinks, + raises
Bottom_colour_3_depth = -0.6; // [-2:0.1:2]

// Pixels darker than this, and not already taken, take colour 3

// PNG darker than %
Bottom_colour_3_limit = 75; // [3:1:99]

// Same pixel size
Bottom_colour_3_PNG = "default.png";

// Same page size
Bottom_colour_3_SVG = "default.svg";

// Depth by shade: number of depth steps, each ideally at least one print layer

// Depth by shade
Bottom_shade_steps = 3; // [2:1:6]

/* [Top text] */
// First line; leave both lines empty for no text

// Blank for none
Top_text = "";

// Second line: below the first, or on the opposite side of the rim for curved text

// Optional
Top_text_line_2 = "";

// Typeface
TopFont = "Roboto:style=Bold"; // font

// Millimetres
Top_text_height = 4; // [1.5:0.1:12]

// Shrink: straight text too long for the face is made smaller until it fits. Fixed: always the height above, cropped by the rim when too long. Curved text is always the height above.

// How long text is sized
Top_text_fit = "shrink"; // [shrink:Shrink to fit the face, fixed:Always the height above]

// Filament
Top_text_colour = "#000000"; // color

// Print or cut
Top_text_finish = "colour"; // [colour:Coloured, cutout:Cut out]

// Negative sinks the text into the face, positive raises it above the face

// - sinks, + raises
Top_text_depth = -0.6; // [-2:0.1:2]

// Cut out text keeps this coloured layer at the bottom of its recess

// Coloured floor, mm
Top_text_floor = 0; // [0:0.1:1]

// Filament
Top_text_floor_colour = "#C0C0C0"; // color

// Straight or curved
Top_text_shape = "line"; // [line:Straight, arc_top:Curved along the top, arc_bottom:Curved along the bottom]

// Space between letters; curved text estimates letter widths, so adjust this by eye

// 1 is normal
Top_letter_spacing = 1; // [0.6:0.05:2]

// Millimetres
Top_text_move_right = 0; // [-12:0.1:12]

// Millimetres
Top_text_move_up = 0; // [-12:0.1:12]

// Degrees
Top_text_turn = 0; // [-180:1:180]

// Cut or colour the top text right through the coin

// Shows on both faces
Top_text_right_through = false;

/* [Bottom text] */
// Use the top text, with its font and placement, on the bottom too

// Wording and place
Bottom_text_copies_top = false;

// First line; leave both lines empty for no text

// Blank for none
Bottom_text = "";

// Second line: below the first, or on the opposite side of the rim for curved text

// Optional
Bottom_text_line_2 = "";

// Typeface
BottomFont = "Roboto:style=Bold"; // font

// Millimetres
Bottom_text_height = 4; // [1.5:0.1:12]

// Shrink: straight text too long for the face is made smaller until it fits. Fixed: always the height above, cropped by the rim when too long. Curved text is always the height above.

// How long text is sized
Bottom_text_fit = "shrink"; // [shrink:Shrink to fit the face, fixed:Always the height above]

// Filament
Bottom_text_colour = "#000000"; // color

// Print or cut
Bottom_text_finish = "colour"; // [colour:Coloured, cutout:Cut out]

// Negative sinks the text into the face, positive raises it above the face

// - sinks, + raises
Bottom_text_depth = -0.6; // [-2:0.1:2]

// Cut out text keeps this coloured layer at the bottom of its recess

// Coloured floor, mm
Bottom_text_floor = 0; // [0:0.1:1]

// Filament
Bottom_text_floor_colour = "#C0C0C0"; // color

// Straight or curved
Bottom_text_shape = "line"; // [line:Straight, arc_top:Curved along the top, arc_bottom:Curved along the bottom]

// Space between letters; curved text estimates letter widths, so adjust this by eye

// 1 is normal
Bottom_letter_spacing = 1; // [0.6:0.05:2]

// Millimetres
Bottom_text_move_right = 0; // [-12:0.1:12]

// Millimetres
Bottom_text_move_up = 0; // [-12:0.1:12]

// Degrees
Bottom_text_turn = 0; // [-180:1:180]

/* [Holes and pockets] */
// Cut-through designs lose the coin pieces they would leave floating, such as the inside of an O or the cells of a grid. Turn off to keep them as loose pieces.

// Drop loose pieces
Cull_loose_pieces = true;

// Right through
Centre_hole = "off"; // [off:None, circle:Circle, outline:Coin outline]

// Circle only
Centre_hole_diameter = 8; // [2:0.1:25]

// Coin shape only
Centre_hole_ring = 6; // [1.2:0.1:15]

// A dip in the middle
Pocket_faces = "off"; // [off:None, top:Top, bottom:Bottom, both:Both]

// Round or coin shape
Pocket_shape = "circle"; // [circle:Circle, outline:Coin outline]

// Circle only
Pocket_diameter = 15; // [4:0.1:30]

// Coin shape only
Pocket_rim = 2.5; // [1.2:0.1:12]

// How deep the pocket goes. A pocket holding raised text or artwork is as deep as the tallest of it, so the work ends level with the face and the coin keeps its thickness.

// Pocket depth, mm
Pocket_depth = 0.6; // [0.2:0.1:1.6]

// Near the edge
Keyring_hole = false;

// Millimetres
Keyring_hole_diameter = 4; // [2:0.1:8]

// Millimetres
Keyring_edge_width = 1.6; // [1.2:0.1:4]

// 90 is the top
Keyring_angle = 90; // [0:1:359]

/* [Custom coin] */
// Set Coin to custom
Custom_shape = "round"; // [round:Round, polygon:Polygon, curve:Curve of constant width, svg:SVG outline]

// Diameter: corner to corner for polygons, the constant width for curves, the longest side for SVG

// At its widest
Custom_diameter = 23.25; // [15:0.01:35]

// Polygon only
Custom_flat_to_flat = 23; // [15:0.01:35]

// Number of sides; a curve of constant width needs an odd number

// Curve: odd number
Custom_sides = 12; // [3:1:20]

// Millimetres
Custom_thickness = 2.3; // [1:0.01:4]

// Filled shapes
Custom_outline_SVG = "default.svg";

/* [Fine tuning] */
// Non-round coins
Corner_rounding = 0; // [0:0.1:8]

// Clear rim kept around artwork and text

// Around art and text
Rim_margin = 1.5; // [0.6:0.1:5]

// Width left between two colours that are both raised or both cut out, or that meet right through with either cut out; 0 lets raised or sunk colours meet

// Millimetres
Gap_between_colours = 0.8; // [0:0.1:2]

// Millimetres
Outline_width = 0.8; // [0.5:0.1:2]

// Print coloured artwork and text at their set depth, with a thin groove around each shape (no effect right through the coin)

// Adds a thin groove
Keep_colour_depth = false;

/* [Hidden] */
$fn = 128;
// Overshoot that keeps a cutter from sharing a face with what it cuts.
EPS = 0.01;
// The side, in the artwork's own units (PNG pixels or SVG units), of the square that marks the middle of a drawing.
MIDDLE_DOT = 0.001;
// Longer than any artwork, in its own units.
BEYOND_ART = 100000;
// The angles that `fit_inside` turns the artwork through. A multiple of four keeps the union's box square.
TURNS = 16;
// The least material left under pockets and between a hole and any edge.
MIN_FLOOR = 0.4;
MIN_WALL = 1.2;
// The narrowest wall between two cuts right through the coin that is allowed, a little over one 0.4 mm nozzle line.
MIN_CUT_WALL = 0.5;
// Parts of a shape narrower than twice this are dropped before it is outlined: they are the fringes of soft edges.
SLIVER = 0.05;
// The thinnest coloured or cut layer.
MIN_LAYER = 0.2;
// The slot number that stands for a face's text, which wins over its artwork.
TEXT = -1;
// Curved text cannot measure letters, so each takes an estimated width, as a multiple of the letter height.
function letter_width(c) =
  len(search(c, "Iijl.,:;'!|")) > 0 ? 0.55
  : len(search(c, " frt()[]-1")) > 0 ? 0.8
  : len(search(c, "W@%")) > 0 ? 1.75
  : len(search(c, "Mmw")) > 0 ? 1.55
  : len(search(c, "abcdeghknopqsuvxyz")) > 0 ? 1
  : 1.15;
// Tightens the estimates so that the default spacing looks like ordinary lettering.
ARC_FIT = 0.82;
// The distance along the rim from the start of a line to the start of letter `i`, in letter heights.
function line_width(line, i) = i <= 0 ? 0 : line_width(line, i - 1) + letter_width(line[i - 1]);
// Space that keeps the body and each coloured inlay as separate shells in the export.
GAP = 0.001;
// Bambu Studio joins outlines closer than twice this (`slice_closing_radius` in the profile MakerWorld's export carries) and then chooses the colour depth itself.
SLICE_CLOSING_RADIUS = 0.049;
// Space that stays open when sliced: twice the closing radius, plus a margin for outlines the slicer rounds.
DEPTH_SPACE = 2 * SLICE_CLOSING_RADIUS + 0.032;

// [id, shape, diameter (or constant width), across flats, sides or notches, thickness]
PRESETS = [
  ["us_25c", "round", 24.26, 0, 0, 1.75],
  ["cad_1", "curve", 26.5, 0, 11, 1.95],
  ["cad_25c", "round", 23.88, 0, 0, 1.58],
  ["eur_1", "round", 23.25, 0, 0, 2.33],
  ["eur_2", "round", 25.75, 0, 0, 2.2],
  ["eur_50c", "round", 24.25, 0, 0, 2.38],
  ["gbp_1", "polygon", 23.43, 23.03, 12, 2.8],
  ["gbp_20p", "curve", 21.4, 0, 7, 1.7],
  ["gbp_2", "round", 28.4, 0, 0, 2.5],
  ["chf_1", "round", 23.2, 0, 0, 1.55],
  ["chf_2", "round", 27.4, 0, 0, 2.15],
  ["pln_1", "round", 23, 0, 0, 1.7],
  ["pln_2", "round", 21.5, 0, 0, 2],
  ["pln_5", "round", 24, 0, 0, 2],
  ["sek_5", "round", 23.75, 0, 0, 1.97],
  ["sek_10", "round", 20.5, 0, 0, 2.9],
  ["dkk_10", "round", 23.35, 0, 0, 2.3],
  ["dkk_20", "round", 27, 0, 0, 2.35],
  ["nok_10", "round", 24, 0, 0, 2],
  ["nok_20", "round", 27.5, 0, 0, 2.2],
  ["czk_10", "round", 24.5, 0, 0, 2.55],
  ["huf_100", "round", 23.8, 0, 0, 2.6],
  ["aud_1", "round", 25, 0, 0, 2.8],
  ["aud_2", "round", 20.5, 0, 0, 2.8],
  ["nzd_1", "round", 23, 0, 0, 2.74],
  ["nzd_2", "round", 26.5, 0, 0, 2.7],
  ["cny_1", "round", 22.25, 0, 0, 1.84],
  ["cny_1_1999", "round", 25, 0, 0, 1.85],
  ["hkd_5", "round", 27, 0, 0, 3.3],
  ["twd_10", "round", 26, 0, 0, 1.88],
  ["krw_100", "round", 24, 0, 0, 1.5],
  ["krw_500", "round", 26.5, 0, 0, 2],
  ["jpy_100", "round", 22.6, 0, 0, 1.7],
  ["sgd_1", "round", 24.65, 0, 0, 2.5],
  ["myr_50sen", "notched", 22.65, 0, 9, 1.92],
  ["zar_5", "round", 26, 0, 0, 3],
  ["aed_1", "round", 24, 0, 0, 2.05],
];

// Notch size of the notched outline, estimated from a central bank photograph (see docs/coin-sources.md).
NOTCH_DEPTH = 0.3;
NOTCH_RADIUS = 1.8;

// A setting typed by hand must be one of the choices the customiser offers, or the coin would silently differ.
CHOICES = [
  ["Custom_shape", Custom_shape, ["round", "polygon", "curve", "svg"]],
  ["Centre_hole", Centre_hole, ["off", "circle", "outline"]],
  ["Pocket_faces", Pocket_faces, ["off", "top", "bottom", "both"]],
  ["Pocket_shape", Pocket_shape, ["circle", "outline"]],
  ["Artwork_faces", Artwork_faces, ["off", "top", "bottom", "both", "through"]],
  ["Top_file_type", Top_file_type, ["png", "svg"]],
  ["Top_fit", Top_fit, ["inside", "across"]],
  ["Top_colours_from", Top_colours_from, ["single", "bands", "relief", "layers", "files"]],
  ["Top_colour_1_finish", Top_colour_1_finish, ["colour", "cutout"]],
  ["Top_colour_2_finish", Top_colour_2_finish, ["colour", "cutout"]],
  ["Top_colour_3_finish", Top_colour_3_finish, ["colour", "cutout"]],
  ["Bottom_file_type", Bottom_file_type, ["same", "png", "svg"]],
  ["Bottom_fit", Bottom_fit, ["inside", "across"]],
  ["Bottom_colours_from", Bottom_colours_from, ["single", "bands", "relief", "layers", "files"]],
  ["Bottom_colour_1_finish", Bottom_colour_1_finish, ["colour", "cutout"]],
  ["Bottom_colour_2_finish", Bottom_colour_2_finish, ["colour", "cutout"]],
  ["Bottom_colour_3_finish", Bottom_colour_3_finish, ["colour", "cutout"]],
  ["Top_text_shape", Top_text_shape, ["line", "arc_top", "arc_bottom"]],
  ["Top_text_fit", Top_text_fit, ["shrink", "fixed"]],
  ["Top_text_finish", Top_text_finish, ["colour", "cutout"]],
  ["Bottom_text_shape", Bottom_text_shape, ["line", "arc_top", "arc_bottom"]],
  ["Bottom_text_fit", Bottom_text_fit, ["shrink", "fixed"]],
  ["Bottom_text_finish", Bottom_text_finish, ["colour", "cutout"]],
];
for (choice = CHOICES)
  assert(len([for (value = choice[2]) if (value == choice[1]) value]) == 1, str("unknown ", choice[0], ": ", choice[1]));

CUSTOM = ["custom", Custom_shape, Custom_diameter, Custom_flat_to_flat, Custom_sides, Custom_thickness];
MATCHES = [for (row = concat(PRESETS, [CUSTOM])) if (row[0] == Coin) row];
assert(len(MATCHES) == 1, str("unknown coin: ", Coin));
SHAPE = MATCHES[0][1];
DIAMETER = MATCHES[0][2];
ACROSS_FLATS = MATCHES[0][3];
SIDES = MATCHES[0][4];
THICKNESS = MATCHES[0][5];

// The radius of the largest centred circle inside the outline. An uploaded outline cannot be measured, so its half size stands in.
INRADIUS = SHAPE == "polygon" ? ACROSS_FLATS / 2
  : SHAPE == "curve" ? DIAMETER - DIAMETER / (2 * cos(90 / SIDES))
  : SHAPE == "notched" ? DIAMETER / 2 - NOTCH_DEPTH
  : DIAMETER / 2;

KEYRING_CENTRE = INRADIUS - Keyring_edge_width - Keyring_hole_diameter / 2;
// A centre hole also has to leave a wall to the keyring hole.
HOLE_LIMIT = Keyring_hole ? KEYRING_CENTRE - Keyring_hole_diameter / 2 - MIN_WALL : INRADIUS - MIN_WALL;
HOLE_DIAMETER = max(0, min(Centre_hole_diameter, 2 * HOLE_LIMIT));
HOLE_INSET = max(Centre_hole_ring, INRADIUS - HOLE_LIMIT);

// Faces are numbered 0 (top) and 1 (bottom).
THROUGH = Artwork_faces == "through";
function recessed(face) = Pocket_faces == "both" || Pocket_faces == (face == 0 ? "top" : "bottom");
function pictured(face) = Artwork_faces == "both" || Artwork_faces == (face == 0 ? "top" : "bottom") || (THROUGH && face == 0);

// The bottom may repeat the top's wording and placement while keeping its own style, depth and colour.
function wording(face, top, bottom) = face == 0 || Bottom_text_copies_top ? top : bottom;
function lines_of(face) = wording(face, [Top_text, Top_text_line_2], [Bottom_text, Bottom_text_line_2]);
THROUGH_TEXT = Top_text_right_through && (Top_text != "" || Top_text_line_2 != "");
// Text that goes right through shows on both faces, so it replaces the bottom's own.
function texted(face) = (lines_of(face)[0] != "" || lines_of(face)[1] != "") && !(THROUGH_TEXT && face == 1);

// Whether a face has artwork or text that stops part of the way through.
function marked(face) =
  (pictured(face) && !THROUGH && sinks(face)) || (texted(face) && !THROUGH_TEXT && !raised(face, TEXT));
// How many of a face's artwork slots have a style.
function slots_styled(face, style) = len([for (slot = [0:slots_of(face) - 1]) if (style_of(face, slot) == style) slot]);
// Whether any of a face's artwork goes into the face.
function sinks(face) = raised_slots(face) < slots_of(face);
// Whether a slot stands above its face. Right through the coin there is nothing to stand on, so the sign is not used.
function raised(face, slot) = !(slot == TEXT ? THROUGH_TEXT : THROUGH) && signed_depth(face, slot) > 0;
function raised_slots(face) = len([for (slot = [0:slots_of(face) - 1]) if (raised(face, slot)) slot]);
function outlined(face) = face == 0 ? Top_outlines_only : Bottom_outlines_only;
// Pockets, artwork and text share the thickness above a floor, split between the faces that use any of it.
function takes_depth(face) = recessed(face) || marked(face);
BUDGET = (THICKNESS - MIN_FLOOR) / max(1, (takes_depth(0) ? 1 : 0) + (takes_depth(1) ? 1 : 0));
// The tallest raised work on a face, 0 when nothing stands above it.
function raised_height(face) = max([0, for (slot = marks_on(face)) if (raised(face, slot)) wanted_depth(face, slot)]);
// A pocket holding raised work is as deep as that work is tall, so the work ends level with the face.
function pocket_wanted(face) = raised_height(face) > 0 ? raised_height(face) : Pocket_depth;
function recess_depth_of(face) =
  recessed(face) ? min(pocket_wanted(face), BUDGET - (marked(face) ? MIN_LAYER : 0)) : 0;

// The bottom may reuse the top's artwork and placement while keeping its own styles, depths and colours.
function artwork(face, top, bottom) = face == 0 || Bottom_file_type == "same" ? top : bottom;
function source_of(face) = artwork(face, Top_file_type, Bottom_file_type);
function mode_of(face) = artwork(face, Top_colours_from, Bottom_colours_from);
function levels_of(face) = artwork(face, Top_shade_steps, Bottom_shade_steps);

// A face's artwork is made of numbered slots, one shape each.
function slots_of(face) =
  mode_of(face) == "single" ? 1 : mode_of(face) == "relief" ? levels_of(face) : artwork(face, Top_colour_count, Bottom_colour_count);
// Relief uses the first slot's style and colour at every step.
function look(face, slot) = mode_of(face) == "relief" ? 0 : slot;
function style_of(face, slot) =
  slot == TEXT ? (face == 0 ? Top_text_finish : Bottom_text_finish) : (face == 0 ? [Top_colour_1_finish, Top_colour_2_finish, Top_colour_3_finish] : [Bottom_colour_1_finish, Bottom_colour_2_finish, Bottom_colour_3_finish])[look(face, slot)];
function colour_of(face, slot) =
  slot == TEXT ? (face == 0 ? Top_text_colour : Bottom_text_colour) : (face == 0 ? [Top_colour_1, Top_colour_2, Top_colour_3] : [Bottom_colour_1, Bottom_colour_2, Bottom_colour_3])[look(face, slot)];
// The depth setting of a slot: negative goes into the face, positive rises above it.
function signed_depth(face, slot) =
  slot == TEXT ? (face == 0 ? Top_text_depth : Bottom_text_depth)
  : (face == 0 ? [Top_colour_1_depth, Top_colour_2_depth, Top_colour_3_depth] : [Bottom_colour_1_depth, Bottom_colour_2_depth, Bottom_colour_3_depth])[look(face, slot)]
    * (mode_of(face) == "relief" ? (slot + 1) / levels_of(face) : 1);
function wanted_depth(face, slot) = abs(signed_depth(face, slot));
// How far a slot goes into its face, or rises from it: only what goes in is limited by the floor.
function image_depth_of(face, slot) =
  raised(face, slot)
    ? (recessed(face) ? min(wanted_depth(face, slot), recess_depth_of(face)) : wanted_depth(face, slot))
    : min(wanted_depth(face, slot), BUDGET - recess_depth_of(face));

function bands_of(face) =
  artwork(face, [Top_colour_1_limit, Top_colour_2_limit, Top_colour_3_limit], [Bottom_colour_1_limit, Bottom_colour_2_limit, Bottom_colour_3_limit]);
// Relief steps run from the widest, shallowest shape to the narrowest, deepest one.
function threshold_of(face, slot) =
  mode_of(face) == "bands" ? bands_of(face)[slot]
  : mode_of(face) == "relief" ? 100 * (levels_of(face) - slot) / (levels_of(face) + 1)
  : artwork(face, Top_threshold, Bottom_threshold);

if (THROUGH_TEXT && (Bottom_text != "" || Bottom_text_line_2 != "" || Bottom_text_copies_top))
  echo("The top text goes right through, so the bottom text is left out");
for (face = [0, 1])
  if (texted(face) && !THROUGH_TEXT && image_depth_of(face, TEXT) < wanted_depth(face, TEXT))
    echo(str("Text depth reduced to ", image_depth_of(face, TEXT), " mm to keep a floor"));

for (face = [0, 1])
  if (pictured(face)) {
    assert(
      source_of(face) == "png" || (mode_of(face) != "bands" && mode_of(face) != "relief"),
      "brightness bands and depth by shade need a PNG"
    );
    assert(source_of(face) == "svg" || mode_of(face) != "layers", "layers need an SVG");
    assert(!THROUGH || mode_of(face) != "relief", "depth by shade cannot go right through the coin");
    assert(
      !THROUGH || !outlined(face) || slots_styled(face, "cutout") == 0,
      "outlines cut right through the coin would leave the colours loose"
    );
    assert(
      !THROUGH || slots_styled(face, "cutout") == 0 || Gap_between_colours >= MIN_CUT_WALL,
      str("Gap between colours must be at least ", MIN_CUT_WALL, " mm when cutting right through")
    );
    assert(
      mode_of(face) != "bands" || (bands_of(face)[0] < bands_of(face)[1] && bands_of(face)[1] < bands_of(face)[2]),
      "colour limits must rise from colour 1 to colour 3"
    );
  }

// Every shape a face carries: its text, then its artwork.
function marks_on(face) =
  concat(texted(face) ? [TEXT] : [], pictured(face) ? [for (slot = [0:slots_of(face) - 1]) slot] : []);

for (face = [0, 1], slot = marks_on(face)) {
  if (!(slot == TEXT ? THROUGH_TEXT : THROUGH)) {
    assert(signed_depth(face, slot) != 0, "a depth cannot be 0: use a negative one to go in, a positive one to rise");
    assert(!(style_of(face, slot) == "cutout" && raised(face, slot)), "a cut out goes into the face: give it a negative depth");
  }
}
for (face = [0, 1]) {
  proud = [
    for (slot = marks_on(face))
      if (raised(face, slot) && image_depth_of(face, slot) > recess_depth_of(face))
        image_depth_of(face, slot) - recess_depth_of(face),
  ];
  if (len(proud) > 0)
    echo(str("Raised work makes the coin up to ", max(proud), " mm thicker on the ", face == 0 ? "top" : "bottom"));
}

if (Centre_hole == "circle" && HOLE_DIAMETER < Centre_hole_diameter)
  echo(str("Centre hole diameter reduced to ", HOLE_DIAMETER, " mm to keep a wall"));
if (Centre_hole == "outline" && HOLE_INSET > Centre_hole_ring)
  echo(str("Centre hole ring widened to ", HOLE_INSET, " mm to clear the keyring hole"));
for (face = [0, 1]) {
  if (recessed(face) && recess_depth_of(face) < pocket_wanted(face))
    echo(str("Pocket depth reduced to ", recess_depth_of(face), " mm to keep a floor"));
  if (pictured(face) && !THROUGH)
    for (slot = [0:slots_of(face) - 1])
      if (image_depth_of(face, slot) < wanted_depth(face, slot))
        echo(str("Artwork depth reduced to ", image_depth_of(face, slot), " mm to keep a floor"));
}

// A regular polygon cut back to a circle, with a flat edge at the top.
module polygon_outline(diameter, across_flats, sides) {
  assert(across_flats <= diameter, "across flats cannot be larger than the diameter");
  intersection() {
    rotate(90 + 180 / sides) circle(r=across_flats / 2 / cos(180 / sides), $fn=sides);
    circle(d=diameter);
  }
}

// A Reuleaux polygon: each side is an arc of radius `width` centred on the opposite corner.
module curve_outline(width, sides) {
  assert(sides % 2 == 1, "a curve of constant width needs an odd number of sides");
  corner = width / (2 * cos(90 / sides));
  steps = ceil($fn / sides) * 2;
  polygon(
    [
      for (k = [0:sides - 1], i = [0:steps - 1])
        let (a = 90 + 360 * k / sides, t = 270 + 360 * k / sides - 90 / sides + 180 / sides * i / steps)
          [corner * cos(a) + width * cos(t), corner * sin(a) + width * sin(t)],
    ]
  );
}

module notched_outline(diameter, notches) {
  difference() {
    circle(d=diameter);
    for (k = [0:notches - 1])
      rotate(90 + 360 * k / notches) translate([diameter / 2 - NOTCH_DEPTH + NOTCH_RADIUS, 0]) circle(r=NOTCH_RADIUS);
  }
}

// Scale child 1 by the factor that fits child 0, which is centred on the origin, into a square of side `side`.
module fit_frame(side)
  projection(cut=true) translate([0, 0, -0.5]) resize([side, side, 0]) union() {
    linear_extrude(1) children(1);
    for (i = [0:3]) translate([0, 0, 2 + 2 * i]) rotate(i * 90) linear_extrude(1) children(0);
  }

// Scale child 1 by the factor that brings the farthest point of child 0, which is centred on the origin, to `radius` from it.
// The engine reports no distances, only bounding boxes, so child 0 is turned through sixteen angles and the union has the
// same box in both directions: its half width is the largest distance from the centre, short by at most the cosine of half a step.
// Sizing to a circle that much smaller keeps the farthest point at or inside `radius`.
module fit_inside(radius)
  projection(cut=true) translate([0, 0, -0.5]) resize([2 * radius * cos(180 / TURNS), 2 * radius * cos(180 / TURNS), 0]) union() {
    linear_extrude(1) children(1);
    for (i = [0:TURNS - 1]) translate([0, 0, 2 + 2 * i]) rotate(i * 360 / TURNS) linear_extrude(1) children(0);
  }

// The bounding box of the children, taken from their hull.
module bounds_box() {
  thin = MIDDLE_DOT / 100;
  intersection() {
    minkowski() { hull() children(); square([thin, BEYOND_ART], center=true); }
    minkowski() { hull() children(); square([BEYOND_ART, thin], center=true); }
  }
}

// A square of side MIDDLE_DOT inside the corner of the children's bounding box that lies towards [x, y], each -1 or 1.
module corner_dot(x, y) {
  intersection() {
    difference() { bounds_box() children(); translate([-x * MIDDLE_DOT, 0]) bounds_box() children(); }
    difference() { bounds_box() children(); translate([0, -y * MIDDLE_DOT]) bounds_box() children(); }
  }
}

// Child 1 moved so that the bounding box of child 0 is centred on the origin, and grown by half of MIDDLE_DOT. The
// engine reports no bounds, so the move is made of shapes: half of each of two opposite corners, reflected and summed,
// is a small square at minus the middle, and adding that to child 1 moves it there.
module centred_on() {
  minkowski() {
    children(1);
    minkowski() {
      scale(-0.5) corner_dot(-1, -1) children(0);
      scale(-0.5) corner_dot(1, 1) children(0);
    }
  }
}

module sharp_outline() {
  if (SHAPE == "round") circle(d=DIAMETER);
  else if (SHAPE == "polygon") polygon_outline(DIAMETER, ACROSS_FLATS, SIDES);
  else if (SHAPE == "curve") curve_outline(DIAMETER, SIDES);
  else if (SHAPE == "notched") notched_outline(DIAMETER, SIDES);
  else
    fit_frame(DIAMETER) {
      hull() import(Custom_outline_SVG, center=true);
      import(Custom_outline_SVG, center=true);
    }
}

module coin_outline() {
  if (Corner_rounding > 0 && SHAPE != "round") offset(r=Corner_rounding) offset(delta=-Corner_rounding) sharp_outline();
  else sharp_outline();
}

// Everything that goes right through the coin.
module hole_shapes() {
  if (Centre_hole == "circle") circle(d=HOLE_DIAMETER);
  if (Centre_hole == "outline") offset(delta=-HOLE_INSET) coin_outline();
  if (Keyring_hole) rotate(Keyring_angle) translate([KEYRING_CENTRE, 0]) circle(d=Keyring_hole_diameter);
}

module recess_shape_2d() {
  if (Pocket_shape == "circle")
    intersection() {
      circle(d=Pocket_diameter);
      offset(delta=-MIN_WALL) coin_outline();
    }
  else offset(delta=-Pocket_rim) coin_outline();
}

// The holes, reaching `beyond` past both faces.
module holes(beyond)
  translate([0, 0, -beyond - EPS]) linear_extrude(THICKNESS + 2 * (beyond + EPS)) hole_shapes();

module voids() {
  holes(0);
  for (face = [0, 1])
    if (recessed(face)) from_face(face, 0, recess_depth_of(face), 0, EPS) recess_shape_2d();
}

// Extrude into a face: from `drop` below its surface to `depth` further in, overshooting `under` inwards and `over` outwards.
module from_face(face, drop, depth, under, over) {
  low = face == 0 ? THICKNESS - drop - depth - under : drop - over;
  translate([0, 0, low]) linear_extrude(depth + under + over) children();
}

// PNG pixels darker (or, inverted, lighter) than the threshold. The height field's base lies just under its lowest
// pixel, so the result is empty when the image holds no pixel on the other side of the threshold.
module png_mask(file, threshold, invert) {
  level = threshold / 100;
  projection(cut=true)
    if (invert) translate([0, 0, -100 * (1 - level)]) surface(file=file, center=true, invert=false);
    else translate([0, 0, 100 * level - 100 / 255]) surface(file=file, center=true, invert=true);
}

// One slot's shape as it comes from the file, before it is sized and placed.
module raw_art(face, slot) {
  file = mode_of(face) == "files" ? slot : 0;
  if (source_of(face) == "png")
    // The slight growth joins pixels that touch only at a corner, which would not extrude into a printable solid.
    offset(delta=0.01)
      png_mask(
        artwork(face, [Top_PNG, Top_colour_2_PNG, Top_colour_3_PNG], [Bottom_PNG, Bottom_colour_2_PNG, Bottom_colour_3_PNG])[file],
        threshold_of(face, slot), artwork(face, Top_invert, Bottom_invert)
      );
  else {
    svg = artwork(face, [Top_SVG, Top_colour_2_SVG, Top_colour_3_SVG], [Bottom_SVG, Bottom_colour_2_SVG, Bottom_colour_3_SVG])[file];
    // Shapes that must stay registered keep their place on the page: centring each import would move them apart.
    if (mode_of(face) == "single") import(svg, center=true);
    else if (mode_of(face) == "layers") import(svg, layer=str("colour", slot + 1), center=false);
    else import(svg, center=false);
  }
}

// The hull of everything a face's slots draw, as it comes from the files.
module drawn_hull(face)
  hull() for (each_slot = [0:slots_of(face) - 1]) raw_art(face, each_slot);

// Children 0 and 1 of `fit_frame` and `fit_inside`, sized for a face by its fit and its percentage of the space inside the rim.
module fit_art(face) {
  share = artwork(face, Top_size, Bottom_size) / 100;
  room = INRADIUS - Rim_margin;
  if (artwork(face, Top_fit, Bottom_fit) == "inside") fit_inside(share * room) { children(0); children(1); }
  else fit_frame(share * 2 * room) { children(0); children(1); }
}

// A slot sized, placed and clipped to the rim, reading correctly when its face is towards the viewer. All of a face's
// slots share one scale and one move to the middle, both taken from everything they draw together.
module placed_art(face, slot) {
  intersection() {
    offset(delta=-Rim_margin) coin_outline();
    mirror([Mirror_bottom ? face : 0, 0, 0])
      translate([artwork(face, Top_move_right, Bottom_move_right), artwork(face, Top_move_up, Bottom_move_up)])
        fit_art(face) {
          centred_on() {
            drawn_hull(face);
            drawn_hull(face);
          }
          centred_on() {
            drawn_hull(face);
            raw_art(face, slot);
          }
        }
  }
}

// Letters spread evenly along the rim, upright to someone reading that part of it. `top` chooses the side.
module arc_text(line, face, top) {
  size = wording(face, Top_text_height, Bottom_text_height);
  radius = INRADIUS - Rim_margin - size / 2;
  // Degrees per letter height, measured at the inner edge of the letters, where they sit closest together.
  step = size * ARC_FIT * wording(face, Top_letter_spacing, Bottom_letter_spacing) / (radius - size / 2) * 180 / PI;
  baseline = top ? radius - size / 2 : -(radius + size / 2);
  if (line != "")
    for (i = [0:len(line) - 1]) {
      along = line_width(line, i) + letter_width(line[i]) / 2 - line_width(line, len(line)) / 2;
      rotate((top ? -1 : 1) * along * step)
        translate([0, baseline])
          text(line[i], size=size, font=wording(face, TopFont, BottomFont), halign="center", valign="baseline");
    }
}

module straight_text(face) {
  size = wording(face, Top_text_height, Bottom_text_height);
  lines = [for (line = lines_of(face)) if (line != "") line];
  for (i = [0:len(lines) - 1])
    translate([0, ((len(lines) - 1) / 2 - i) * size * 1.4])
      text(
        lines[i], size=size, font=wording(face, TopFont, BottomFont), halign="center", valign="center",
        spacing=wording(face, Top_letter_spacing, Bottom_letter_spacing)
      );
}

// Far beyond any shape on a coin, in millimetres.
BEYOND_COIN = 1000;

// The child when none of it lies outside the circle of radius `room`, and nothing otherwise. An offset of nothing is nothing,
// so growing what sticks out past the circle covers the child whole when anything does, and subtracting it empties the child.
module only_inside(room)
  difference() {
    children();
    offset(delta=BEYOND_COIN) difference() { children(); circle(r=room); }
  }

// The child at its own size if it lies inside the circle of radius `room`, and otherwise scaled down until it does.
module shrunk_to_fit(room) {
  only_inside(room) children();
  difference() {
    fit_inside(room) { children(); children(); }
    offset(delta=BEYOND_COIN) only_inside(room) children();
  }
}

// A face's text, placed and clipped to the rim, reading correctly when its face is towards the viewer.
module text_area(face) {
  layout = wording(face, Top_text_shape, Bottom_text_shape);
  intersection() {
    offset(delta=-Rim_margin) coin_outline();
    mirror([Mirror_bottom ? face : 0, 0, 0])
      translate([wording(face, Top_text_move_right, Bottom_text_move_right), wording(face, Top_text_move_up, Bottom_text_move_up)])
        rotate(wording(face, Top_text_turn, Bottom_text_turn)) {
          if (layout == "line" && wording(face, Top_text_fit, Bottom_text_fit) == "shrink")
            shrunk_to_fit(INRADIUS - Rim_margin) straight_text(face);
          else if (layout == "line") straight_text(face);
          else {
            arc_text(lines_of(face)[0], face, layout == "arc_top");
            arc_text(lines_of(face)[1], face, layout != "arc_top");
          }
        }
  }
}

// Offsets that make this space are chamfered: mitred ones leave places on finely detailed outlines where it closes.
// The space a shape needs around it. Only a coloured shape with a floor can keep its depth: one that goes right through would be left unattached.
function space_around(face, slot) =
  Keep_colour_depth && style_of(face, slot) == "colour" && !raised(face, slot) && !(slot == TEXT ? THROUGH_TEXT : THROUGH)
    ? DEPTH_SPACE : GAP;
// Two neighbouring colours keep a border of the coin between them when both are raised or both sunk as pockets, or when
// they meet right through with either cut out. Outlines share the line along a boundary instead.
function walled(face, slot, other) =
  slot != TEXT && other != TEXT && !outlined(face)
  && (
    THROUGH ? style_of(face, slot) == "cutout" || style_of(face, other) == "cutout"
    : (raised(face, slot) && raised(face, other)) || (style_of(face, slot) == "cutout" && style_of(face, other) == "cutout")
  );
function space_between(face, slot, other_face, other_slot) =
  walled(face, slot, other_slot) ? max(GAP, Gap_between_colours)
  : max(space_around(face, slot), space_around(other_face, other_slot));

module without_slivers() offset(delta=SLIVER, chamfer=true) offset(delta=-SLIVER, chamfer=true) children();

// What a slot covers on its face: its artwork, or a line along the artwork's boundary kept inside the rim.
module slot_shape(face, slot) {
  if (outlined(face))
    intersection() {
      offset(delta=-Rim_margin) coin_outline();
      difference() {
        offset(delta=Outline_width / 2, chamfer=true) without_slivers() placed_art(face, slot);
        offset(delta=-Outline_width / 2, chamfer=true) without_slivers() placed_art(face, slot);
      }
    }
  else placed_art(face, slot);
}

// A slot's own area. Where colours overlap the lower number wins, with a space so their inlays stay separate. Relief
// steps are nested on purpose and share one colour.
module slot_area(face, slot) {
  if (slot == TEXT) text_area(face);
  else
    difference() {
      slot_shape(face, slot);
      if (mode_of(face) != "relief")
        for (earlier = [0:1:slot - 1]) offset(delta=space_between(face, slot, face, earlier), chamfer=true) slot_shape(face, earlier);
      // Text lies on top of artwork.
      if (texted(face)) offset(delta=space_between(face, slot, face, TEXT), chamfer=true) text_area(face);
      if (THROUGH_TEXT && face == 1) offset(delta=space_between(face, slot, 0, TEXT), chamfer=true) text_area(0);
    }
}

// Artwork standing on its face, or on the floor of a pocket in it, a hair clear of the surface so it stays its own piece.
module raised_solid(face, slot) {
  height = image_depth_of(face, slot);
  from_face(face, -height, height - GAP, 0, 0)
    difference() {
      slot_area(face, slot);
      if (recessed(face)) recess_shape_2d();
    }
  if (recessed(face))
    from_face(face, recess_depth_of(face) - height, height - GAP, 0, 0)
      intersection() {
        slot_area(face, slot);
        recess_shape_2d();
      }
}

// The solid a slot occupies. With `cutter` it is larger, for removing from the body: its floor by `GAP`, its sides by
// the space the slot needs around it.

// The area a design that goes right through takes out of the coin. Filling its holes also removes the pieces of coin
// they enclose, which would otherwise print as loose parts. The colour that fills the cut keeps its drawn shape, so
// a colour nested inside another keeps its own place.
module through_area(face, slot, cutter) {
  if (cutter && Cull_loose_pieces) fill() slot_area(face, slot);
  else slot_area(face, slot);
}

module image_solid(face, slot, cutter) {
  under = cutter ? GAP : 0;
  side = cutter ? space_around(face, slot) : 0;
  over = cutter ? EPS : 0;
  if (raised(face, slot)) raised_solid(face, slot);
  else if (slot == TEXT ? THROUGH_TEXT : THROUGH)
    difference() {
      translate([0, 0, -over]) linear_extrude(THICKNESS + 2 * over) offset(delta=side, chamfer=true) through_area(face, slot, cutter);
      // Text on either face lies on top of artwork that goes right through.
      if (slot != TEXT)
        for (other = [0, 1])
          if (texted(other)) image_solid(other, TEXT, true);
    }
  else {
    from_face(face, 0, image_depth_of(face, slot), under, over)
      offset(delta=side, chamfer=true) difference() {
        slot_area(face, slot);
        if (recessed(face)) recess_shape_2d();
      }
    // Artwork and text over a pocket sit on the pocket's floor.
    if (recessed(face))
      from_face(face, recess_depth_of(face), image_depth_of(face, slot), under, over)
        offset(delta=side, chamfer=true) intersection() {
          slot_area(face, slot);
          recess_shape_2d();
        }
  }
}

color(Coin_colour) difference() {
  linear_extrude(THICKNESS) coin_outline();
  voids();
  for (face = [0, 1], slot = marks_on(face))
    if (!raised(face, slot)) image_solid(face, slot, true);
}

// The coloured layer at the bottom of a cut out text's recess: the thickness asked for, leaving the recess at least a print layer deep.
function text_floor(face) =
  texted(face) && style_of(face, TEXT) == "cutout" && !THROUGH_TEXT && !raised(face, TEXT)
    ? max(0, min(wording(face, Top_text_floor, Bottom_text_floor), image_depth_of(face, TEXT) - MIN_LAYER))
    : 0;

for (face = [0, 1])
  if (text_floor(face) > 0)
    color(wording(face, Top_text_floor_colour, Bottom_text_floor_colour)) difference() {
      union() {
        from_face(face, image_depth_of(face, TEXT) - text_floor(face), text_floor(face), 0, 0)
          difference() {
            text_area(face);
            if (recessed(face)) recess_shape_2d();
          }
        // Text over a pocket sits on the pocket's floor.
        if (recessed(face))
          from_face(face, recess_depth_of(face) + image_depth_of(face, TEXT) - text_floor(face), text_floor(face), 0, 0)
            intersection() {
              text_area(face);
              recess_shape_2d();
            }
      }
      voids();
    }

for (face = [0, 1], slot = marks_on(face))
  if (style_of(face, slot) != "cutout")
    color(colour_of(face, slot)) difference() {
      image_solid(face, slot, false);
      // Raised artwork stands outside the coin, where only the holes reach: a pocket is the room it stands in.
      if (raised(face, slot)) holes(image_depth_of(face, slot));
      else voids();
    }
