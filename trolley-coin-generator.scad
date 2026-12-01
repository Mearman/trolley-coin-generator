// Trolley Coin Generator, https://github.com/Mearman/trolley-coin-generator
// Licensed CC BY-NC-SA 4.0. Dimensions are millimetres; sources are listed in docs/coin-sources.md.

/* [Coin] */
// Which coin the token matches
coin = "gbp_1"; // [us_25c:US quarter, cad_1:Canada 1 dollar, cad_25c:Canada 25 cents, eur_1:Euro 1, eur_2:Euro 2, eur_50c:Euro 50 cent, gbp_1:UK 1 pound, gbp_20p:UK 20 pence, gbp_2:UK 2 pounds, chf_1:Swiss 1 franc, chf_2:Swiss 2 francs, pln_1:Poland 1 zloty, pln_2:Poland 2 zlote, pln_5:Poland 5 zlotych, sek_5:Sweden 5 kronor, sek_10:Sweden 10 kronor, dkk_10:Denmark 10 kroner, dkk_20:Denmark 20 kroner, nok_10:Norway 10 kroner, nok_20:Norway 20 kroner, czk_10:Czech 10 korun, huf_100:Hungary 100 forint, aud_1:Australia 1 dollar, aud_2:Australia 2 dollars, nzd_1:New Zealand 1 dollar, nzd_2:New Zealand 2 dollars, cny_1:China 1 yuan (2019), cny_1_1999:China 1 yuan (1999), hkd_5:Hong Kong 5 dollars, twd_10:Taiwan 10 dollars, krw_100:Korea 100 won, krw_500:Korea 500 won, jpy_100:Japan 100 yen, sgd_1:Singapore 1 dollar, myr_50sen:Malaysia 50 sen, zar_5:South Africa 5 rand, aed_1:UAE 1 dirham, custom:Custom coin]
// Colour of the coin
body_color = "#C0C0C0"; // color
// Rounds the corners of coins that are not circles
corner_rounding = 0; // [0:0.1:8]

/* [Custom coin] */
// Outline of a custom coin
custom_shape = "round"; // [round:Round, polygon:Polygon, curve:Curve of constant width, svg:SVG outline]
// Diameter: corner to corner for polygons, the constant width for curves, the longest side for SVG
custom_diameter = 23.25; // [15:0.01:35]
// Flat to flat distance of a polygon
custom_across_flats = 23; // [15:0.01:35]
// Number of sides; a curve of constant width needs an odd number
custom_sides = 12; // [3:1:20]
// Thickness
custom_thickness = 2.3; // [1:0.01:4]
// Upload the outline of a custom coin as filled shapes
outline_svg = "default.svg";

/* [Centre hole] */
// A hole through the middle
hole_shape = "off"; // [off:None, circle:Circle, outline:Coin outline]
// Diameter of a circular hole
hole_diameter = 8; // [2:0.1:25]
// Width of the ring left around an outline-shaped hole
hole_inset = 6; // [1.2:0.1:15]

/* [Centre recess] */
// Faces with a shallow pocket in the middle
recess_faces = "off"; // [off:None, top:Top, bottom:Bottom, both:Both]
// Shape of the pocket
recess_shape = "circle"; // [circle:Circle, outline:Coin outline]
// Diameter of a circular pocket
recess_diameter = 15; // [4:0.1:30]
// Width of the rim left around an outline-shaped pocket
recess_inset = 2.5; // [1.2:0.1:12]
// Depth of each pocket, reduced if needed to keep a floor
recess_depth = 0.6; // [0.2:0.1:1.6]

/* [Keyring hole] */
// A small hole near the edge
keyring = false;
// Diameter of the keyring hole
keyring_diameter = 4; // [2:0.1:8]
// Material left between the keyring hole and the edge
keyring_margin = 1.6; // [1.2:0.1:4]
// Position around the coin in degrees; 90 is the top
keyring_angle = 90; // [0:1:359]

/* [Images] */
// Faces that carry artwork
image_layout = "off"; // [off:None, top:Top, bottom:Bottom, both:Both faces, through:All the way through]
// Clear rim kept around artwork and text
image_margin = 1.5; // [0.6:0.1:5]
// Width left between two colours that are both raised or both cut out, or that meet right through with either cut out; 0 lets raised or sunk colours meet
colour_border = 0.8; // [0:0.1:2]
// Width of the lines on a face that shows outlines
outline_width = 0.8; // [0.5:0.1:2]
// Print coloured artwork and text at their set depth, with a thin groove around each shape (no effect right through the coin)
keep_colour_depth = false;

/* [Top image] */
// Kind of file to use
top_source = "png"; // [png:PNG, svg:SVG]
// How the artwork becomes shapes
top_mode = "single"; // [single:One colour, bands:PNG brightness bands, relief:PNG depth by shade, layers:SVG layers named colour1 to colour3, files:One file per colour]
// Draw a line round each colour's shape instead of filling it
top_outline = false;
// PNG artwork: dark shapes on an opaque light background (also the first file when using one file per colour)
top_png = "default.png";
// SVG artwork made of filled shapes (also the first file when using one file per colour)
top_svg = "default.svg";
// Longest side of the artwork as a percentage of the space inside the rim
top_size = 70; // [10:1:150]
// Move right as seen from this face
top_x = 0; // [-12:0.1:12]
// Move up as seen from this face
top_y = 0; // [-12:0.1:12]
// How dark a PNG pixel must be to belong to the shape, in percent
top_threshold = 50; // [1:1:99]
// Use the light pixels of a PNG instead of the dark ones
top_invert = false;

/* [Top colours] */
// Number of colours for brightness bands, layers or separate files
top_colours = 2; // [1:1:3]
// Colour 1: print the shape in a filament colour or cut it out
top_style = "colour"; // [colour:Different colour, cutout:Cutout]
// Colour 1: negative goes into the face, positive rises above it (the furthest step in relief)
top_depth = -0.6; // [-2:0.1:2]
// Colour 1: filament colour
top_color = "#000000"; // color
// Colour 2: print the shape in a filament colour or cut it out
top_style_2 = "colour"; // [colour:Different colour, cutout:Cutout]
// Colour 2: negative goes into the face, positive rises above it (the furthest step in relief)
top_depth_2 = -0.6; // [-2:0.1:2]
// Colour 2: filament colour
top_color_2 = "#FF0000"; // color
// Colour 3: print the shape in a filament colour or cut it out
top_style_3 = "colour"; // [colour:Different colour, cutout:Cutout]
// Colour 3: negative goes into the face, positive rises above it (the furthest step in relief)
top_depth_3 = -0.6; // [-2:0.1:2]
// Colour 3: filament colour
top_color_3 = "#0000FF"; // color
// Brightness bands: pixels darker than this percentage take colour 1
top_band_1 = 25; // [1:1:97]
// Pixels darker than this, and not already taken, take colour 2
top_band_2 = 50; // [2:1:98]
// Pixels darker than this, and not already taken, take colour 3
top_band_3 = 75; // [3:1:99]
// Depth by shade: number of depth steps, each ideally at least one print layer
top_levels = 3; // [2:1:6]
// Second PNG when using one file per colour; make every file the same pixel size
top_png_2 = "default.png";
// Third PNG when using one file per colour
top_png_3 = "default.png";
// Second SVG when using one file per colour; give every file the same page size
top_svg_2 = "default.svg";
// Third SVG when using one file per colour
top_svg_3 = "default.svg";

/* [Bottom image] */
// Kind of file to use
bottom_source = "same"; // [same:Same artwork as the top, png:PNG, svg:SVG]
// How the artwork becomes shapes
bottom_mode = "single"; // [single:One colour, bands:PNG brightness bands, relief:PNG depth by shade, layers:SVG layers named colour1 to colour3, files:One file per colour]
// Draw a line round each colour's shape instead of filling it
bottom_outline = false;
// PNG artwork: dark shapes on an opaque light background (also the first file when using one file per colour)
bottom_png = "default.png";
// SVG artwork made of filled shapes (also the first file when using one file per colour)
bottom_svg = "default.svg";
// Longest side of the artwork as a percentage of the space inside the rim
bottom_size = 70; // [10:1:150]
// Move right as seen from this face
bottom_x = 0; // [-12:0.1:12]
// Move up as seen from this face
bottom_y = 0; // [-12:0.1:12]
// How dark a PNG pixel must be to belong to the shape, in percent
bottom_threshold = 50; // [1:1:99]
// Use the light pixels of a PNG instead of the dark ones
bottom_invert = false;

/* [Bottom colours] */
// Number of colours for brightness bands, layers or separate files
bottom_colours = 2; // [1:1:3]
// Colour 1: print the shape in a filament colour or cut it out
bottom_style = "colour"; // [colour:Different colour, cutout:Cutout]
// Colour 1: negative goes into the face, positive rises above it (the furthest step in relief)
bottom_depth = -0.6; // [-2:0.1:2]
// Colour 1: filament colour
bottom_color = "#000000"; // color
// Colour 2: print the shape in a filament colour or cut it out
bottom_style_2 = "colour"; // [colour:Different colour, cutout:Cutout]
// Colour 2: negative goes into the face, positive rises above it (the furthest step in relief)
bottom_depth_2 = -0.6; // [-2:0.1:2]
// Colour 2: filament colour
bottom_color_2 = "#FF0000"; // color
// Colour 3: print the shape in a filament colour or cut it out
bottom_style_3 = "colour"; // [colour:Different colour, cutout:Cutout]
// Colour 3: negative goes into the face, positive rises above it (the furthest step in relief)
bottom_depth_3 = -0.6; // [-2:0.1:2]
// Colour 3: filament colour
bottom_color_3 = "#0000FF"; // color
// Brightness bands: pixels darker than this percentage take colour 1
bottom_band_1 = 25; // [1:1:97]
// Pixels darker than this, and not already taken, take colour 2
bottom_band_2 = 50; // [2:1:98]
// Pixels darker than this, and not already taken, take colour 3
bottom_band_3 = 75; // [3:1:99]
// Depth by shade: number of depth steps, each ideally at least one print layer
bottom_levels = 3; // [2:1:6]
// Second PNG when using one file per colour; make every file the same pixel size
bottom_png_2 = "default.png";
// Third PNG when using one file per colour
bottom_png_3 = "default.png";
// Second SVG when using one file per colour; give every file the same page size
bottom_svg_2 = "default.svg";
// Third SVG when using one file per colour
bottom_svg_3 = "default.svg";

/* [Top text] */
// First line; leave both lines empty for no text
top_text = "";
// Second line: below the first, or on the opposite side of the rim for curved text
top_text_2 = "";
// Cut or colour the top text right through the coin
top_text_through = false;
// Straight, or curved along the rim starting at the top or bottom
top_text_layout = "line"; // [line:Straight, arc_top:Curved along the top, arc_bottom:Curved along the bottom]
// Font
top_font = "Roboto:style=Bold"; // font
// Letter height
top_text_size = 4; // [1.5:0.1:12]
// Space between letters; curved text estimates letter widths, so adjust this by eye
top_text_spacing = 1; // [0.6:0.05:2]
// Move right as seen from this face
top_text_x = 0; // [-12:0.1:12]
// Move up as seen from this face
top_text_y = 0; // [-12:0.1:12]
// Turn anticlockwise as seen from this face
top_text_rotation = 0; // [-180:1:180]
// Print the text in a colour or cut it out
top_text_style = "colour"; // [colour:Different colour, cutout:Cutout]
// Negative sinks the text into the face, positive raises it above the face
top_text_depth = -0.6; // [-2:0.1:2]
// Filament colour of the text
top_text_color = "#000000"; // color

/* [Bottom text] */
// First line; leave both lines empty for no text
bottom_text = "";
// Second line: below the first, or on the opposite side of the rim for curved text
bottom_text_2 = "";
// Use the top text, with its font and placement, on the bottom too
bottom_text_repeat = false;
// Straight, or curved along the rim starting at the top or bottom
bottom_text_layout = "line"; // [line:Straight, arc_top:Curved along the top, arc_bottom:Curved along the bottom]
// Font
bottom_font = "Roboto:style=Bold"; // font
// Letter height
bottom_text_size = 4; // [1.5:0.1:12]
// Space between letters; curved text estimates letter widths, so adjust this by eye
bottom_text_spacing = 1; // [0.6:0.05:2]
// Move right as seen from this face
bottom_text_x = 0; // [-12:0.1:12]
// Move up as seen from this face
bottom_text_y = 0; // [-12:0.1:12]
// Turn anticlockwise as seen from this face
bottom_text_rotation = 0; // [-180:1:180]
// Print the text in a colour or cut it out
bottom_text_style = "colour"; // [colour:Different colour, cutout:Cutout]
// Negative sinks the text into the face, positive raises it above the face
bottom_text_depth = -0.6; // [-2:0.1:2]
// Filament colour of the text
bottom_text_color = "#000000"; // color

/* [Hidden] */
$fn = 128;
// Overshoot that keeps a cutter from sharing a face with what it cuts.
EPS = 0.01;
// The side, in the artwork's own units (PNG pixels or SVG units), of the square that marks the middle of a drawing.
MIDDLE_DOT = 0.001;
// Longer than any artwork, in its own units.
BEYOND_ART = 100000;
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
  ["custom_shape", custom_shape, ["round", "polygon", "curve", "svg"]],
  ["hole_shape", hole_shape, ["off", "circle", "outline"]],
  ["recess_faces", recess_faces, ["off", "top", "bottom", "both"]],
  ["recess_shape", recess_shape, ["circle", "outline"]],
  ["image_layout", image_layout, ["off", "top", "bottom", "both", "through"]],
  ["top_source", top_source, ["png", "svg"]],
  ["top_mode", top_mode, ["single", "bands", "relief", "layers", "files"]],
  ["top_style", top_style, ["colour", "cutout"]],
  ["top_style_2", top_style_2, ["colour", "cutout"]],
  ["top_style_3", top_style_3, ["colour", "cutout"]],
  ["bottom_source", bottom_source, ["same", "png", "svg"]],
  ["bottom_mode", bottom_mode, ["single", "bands", "relief", "layers", "files"]],
  ["bottom_style", bottom_style, ["colour", "cutout"]],
  ["bottom_style_2", bottom_style_2, ["colour", "cutout"]],
  ["bottom_style_3", bottom_style_3, ["colour", "cutout"]],
  ["top_text_layout", top_text_layout, ["line", "arc_top", "arc_bottom"]],
  ["top_text_style", top_text_style, ["colour", "cutout"]],
  ["bottom_text_layout", bottom_text_layout, ["line", "arc_top", "arc_bottom"]],
  ["bottom_text_style", bottom_text_style, ["colour", "cutout"]],
];
for (choice = CHOICES)
  assert(len([for (value = choice[2]) if (value == choice[1]) value]) == 1, str("unknown ", choice[0], ": ", choice[1]));

CUSTOM = ["custom", custom_shape, custom_diameter, custom_across_flats, custom_sides, custom_thickness];
MATCHES = [for (row = concat(PRESETS, [CUSTOM])) if (row[0] == coin) row];
assert(len(MATCHES) == 1, str("unknown coin: ", coin));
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

KEYRING_CENTRE = INRADIUS - keyring_margin - keyring_diameter / 2;
// A centre hole also has to leave a wall to the keyring hole.
HOLE_LIMIT = keyring ? KEYRING_CENTRE - keyring_diameter / 2 - MIN_WALL : INRADIUS - MIN_WALL;
HOLE_DIAMETER = max(0, min(hole_diameter, 2 * HOLE_LIMIT));
HOLE_INSET = max(hole_inset, INRADIUS - HOLE_LIMIT);

// Faces are numbered 0 (top) and 1 (bottom).
THROUGH = image_layout == "through";
function recessed(face) = recess_faces == "both" || recess_faces == (face == 0 ? "top" : "bottom");
function pictured(face) = image_layout == "both" || image_layout == (face == 0 ? "top" : "bottom") || (THROUGH && face == 0);

// The bottom may repeat the top's wording and placement while keeping its own style, depth and colour.
function wording(face, top, bottom) = face == 0 || bottom_text_repeat ? top : bottom;
function lines_of(face) = wording(face, [top_text, top_text_2], [bottom_text, bottom_text_2]);
THROUGH_TEXT = top_text_through && (top_text != "" || top_text_2 != "");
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
function outlined(face) = face == 0 ? top_outline : bottom_outline;
// Pockets, artwork and text share the thickness above a floor, split between the faces that use any of it.
function takes_depth(face) = recessed(face) || marked(face);
BUDGET = (THICKNESS - MIN_FLOOR) / max(1, (takes_depth(0) ? 1 : 0) + (takes_depth(1) ? 1 : 0));
function recess_depth_of(face) =
  recessed(face) ? min(recess_depth, BUDGET - (marked(face) ? MIN_LAYER : 0)) : 0;

// The bottom may reuse the top's artwork and placement while keeping its own styles, depths and colours.
function artwork(face, top, bottom) = face == 0 || bottom_source == "same" ? top : bottom;
function source_of(face) = artwork(face, top_source, bottom_source);
function mode_of(face) = artwork(face, top_mode, bottom_mode);
function levels_of(face) = artwork(face, top_levels, bottom_levels);

// A face's artwork is made of numbered slots, one shape each.
function slots_of(face) =
  mode_of(face) == "single" ? 1 : mode_of(face) == "relief" ? levels_of(face) : artwork(face, top_colours, bottom_colours);
// Relief uses the first slot's style and colour at every step.
function look(face, slot) = mode_of(face) == "relief" ? 0 : slot;
function style_of(face, slot) =
  slot == TEXT ? (face == 0 ? top_text_style : bottom_text_style) : (face == 0 ? [top_style, top_style_2, top_style_3] : [bottom_style, bottom_style_2, bottom_style_3])[look(face, slot)];
function colour_of(face, slot) =
  slot == TEXT ? (face == 0 ? top_text_color : bottom_text_color) : (face == 0 ? [top_color, top_color_2, top_color_3] : [bottom_color, bottom_color_2, bottom_color_3])[look(face, slot)];
// The depth setting of a slot: negative goes into the face, positive rises above it.
function signed_depth(face, slot) =
  slot == TEXT ? (face == 0 ? top_text_depth : bottom_text_depth)
  : (face == 0 ? [top_depth, top_depth_2, top_depth_3] : [bottom_depth, bottom_depth_2, bottom_depth_3])[look(face, slot)]
    * (mode_of(face) == "relief" ? (slot + 1) / levels_of(face) : 1);
function wanted_depth(face, slot) = abs(signed_depth(face, slot));
// How far a slot goes into its face, or rises from it: only what goes in is limited by the floor.
function image_depth_of(face, slot) =
  raised(face, slot) ? wanted_depth(face, slot) : min(wanted_depth(face, slot), BUDGET - recess_depth_of(face));

function bands_of(face) =
  artwork(face, [top_band_1, top_band_2, top_band_3], [bottom_band_1, bottom_band_2, bottom_band_3]);
// Relief steps run from the widest, shallowest shape to the narrowest, deepest one.
function threshold_of(face, slot) =
  mode_of(face) == "bands" ? bands_of(face)[slot]
  : mode_of(face) == "relief" ? 100 * (levels_of(face) - slot) / (levels_of(face) + 1)
  : artwork(face, top_threshold, bottom_threshold);

if (THROUGH_TEXT && (bottom_text != "" || bottom_text_2 != "" || bottom_text_repeat))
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
      !THROUGH || slots_styled(face, "cutout") == 0 || colour_border >= MIN_CUT_WALL,
      str("colour_border must be at least ", MIN_CUT_WALL, " mm when cutting right through")
    );
    assert(
      mode_of(face) != "bands" || (bands_of(face)[0] < bands_of(face)[1] && bands_of(face)[1] < bands_of(face)[2]),
      "band percentages must rise from colour 1 to colour 3"
    );
  }

// Every shape a face carries: its text, then its artwork.
function marks_on(face) =
  concat(texted(face) ? [TEXT] : [], pictured(face) ? [for (slot = [0:slots_of(face) - 1]) slot] : []);

for (face = [0, 1], slot = marks_on(face)) {
  if (!(slot == TEXT ? THROUGH_TEXT : THROUGH)) {
    assert(signed_depth(face, slot) != 0, "a depth cannot be 0: use a negative one to go in, a positive one to rise");
    assert(!(style_of(face, slot) == "cutout" && raised(face, slot)), "a cutout goes into the face: give it a negative depth");
  }
}
for (face = [0, 1]) {
  proud = [
    for (slot = marks_on(face))
      if (raised(face, slot) && wanted_depth(face, slot) > recess_depth_of(face))
        wanted_depth(face, slot) - recess_depth_of(face),
  ];
  if (len(proud) > 0)
    echo(str("Raised work makes the coin up to ", max(proud), " mm thicker on the ", face == 0 ? "top" : "bottom"));
}

if (hole_shape == "circle" && HOLE_DIAMETER < hole_diameter)
  echo(str("Centre hole diameter reduced to ", HOLE_DIAMETER, " mm to keep a wall"));
if (hole_shape == "outline" && HOLE_INSET > hole_inset)
  echo(str("Centre hole ring widened to ", HOLE_INSET, " mm to clear the keyring hole"));
for (face = [0, 1]) {
  if (recessed(face) && recess_depth_of(face) < recess_depth)
    echo(str("Recess depth reduced to ", recess_depth_of(face), " mm to keep a floor"));
  if (pictured(face) && !THROUGH)
    for (slot = [0:slots_of(face) - 1])
      if (image_depth_of(face, slot) < wanted_depth(face, slot))
        echo(str("Image depth reduced to ", image_depth_of(face, slot), " mm to keep a floor"));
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
      hull() import(outline_svg, center=true);
      import(outline_svg, center=true);
    }
}

module coin_outline() {
  if (corner_rounding > 0 && SHAPE != "round") offset(r=corner_rounding) offset(delta=-corner_rounding) sharp_outline();
  else sharp_outline();
}

// Everything that goes right through the coin.
module hole_shapes() {
  if (hole_shape == "circle") circle(d=HOLE_DIAMETER);
  if (hole_shape == "outline") offset(delta=-HOLE_INSET) coin_outline();
  if (keyring) rotate(keyring_angle) translate([KEYRING_CENTRE, 0]) circle(d=keyring_diameter);
}

module recess_shape_2d() {
  if (recess_shape == "circle")
    intersection() {
      circle(d=recess_diameter);
      offset(delta=-MIN_WALL) coin_outline();
    }
  else offset(delta=-recess_inset) coin_outline();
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
        artwork(face, [top_png, top_png_2, top_png_3], [bottom_png, bottom_png_2, bottom_png_3])[file],
        threshold_of(face, slot), artwork(face, top_invert, bottom_invert)
      );
  else {
    svg = artwork(face, [top_svg, top_svg_2, top_svg_3], [bottom_svg, bottom_svg_2, bottom_svg_3])[file];
    // Shapes that must stay registered keep their place on the page: centring each import would move them apart.
    if (mode_of(face) == "single") import(svg, center=true);
    else if (mode_of(face) == "layers") import(svg, layer=str("colour", slot + 1), center=false);
    else import(svg, center=false);
  }
}

// The hull of everything a face's slots draw, as it comes from the files.
module drawn_hull(face)
  hull() for (each_slot = [0:slots_of(face) - 1]) raw_art(face, each_slot);

// A slot sized, placed and clipped to the rim, reading correctly when its face is towards the viewer. All of a face's
// slots share one scale and one move to the middle, both taken from everything they draw together.
module placed_art(face, slot) {
  side = artwork(face, top_size, bottom_size) / 100 * 2 * (INRADIUS - image_margin);
  intersection() {
    offset(delta=-image_margin) coin_outline();
    mirror([face, 0, 0])
      translate([artwork(face, top_x, bottom_x), artwork(face, top_y, bottom_y)])
        fit_frame(side) {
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
  size = wording(face, top_text_size, bottom_text_size);
  radius = INRADIUS - image_margin - size / 2;
  // Degrees per letter height, measured at the inner edge of the letters, where they sit closest together.
  step = size * ARC_FIT * wording(face, top_text_spacing, bottom_text_spacing) / (radius - size / 2) * 180 / PI;
  baseline = top ? radius - size / 2 : -(radius + size / 2);
  if (line != "")
    for (i = [0:len(line) - 1]) {
      along = line_width(line, i) + letter_width(line[i]) / 2 - line_width(line, len(line)) / 2;
      rotate((top ? -1 : 1) * along * step)
        translate([0, baseline])
          text(line[i], size=size, font=wording(face, top_font, bottom_font), halign="center", valign="baseline");
    }
}

module straight_text(face) {
  size = wording(face, top_text_size, bottom_text_size);
  lines = [for (line = lines_of(face)) if (line != "") line];
  for (i = [0:len(lines) - 1])
    translate([0, ((len(lines) - 1) / 2 - i) * size * 1.4])
      text(
        lines[i], size=size, font=wording(face, top_font, bottom_font), halign="center", valign="center",
        spacing=wording(face, top_text_spacing, bottom_text_spacing)
      );
}

// A face's text, placed and clipped to the rim, reading correctly when its face is towards the viewer.
module text_area(face) {
  layout = wording(face, top_text_layout, bottom_text_layout);
  intersection() {
    offset(delta=-image_margin) coin_outline();
    mirror([face, 0, 0])
      translate([wording(face, top_text_x, bottom_text_x), wording(face, top_text_y, bottom_text_y)])
        rotate(wording(face, top_text_rotation, bottom_text_rotation)) {
          if (layout == "line") straight_text(face);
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
  keep_colour_depth && style_of(face, slot) == "colour" && !raised(face, slot) && !(slot == TEXT ? THROUGH_TEXT : THROUGH)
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
  walled(face, slot, other_slot) ? max(GAP, colour_border)
  : max(space_around(face, slot), space_around(other_face, other_slot));

module without_slivers() offset(delta=SLIVER, chamfer=true) offset(delta=-SLIVER, chamfer=true) children();

// What a slot covers on its face: its artwork, or a line along the artwork's boundary kept inside the rim.
module slot_shape(face, slot) {
  if (outlined(face))
    intersection() {
      offset(delta=-image_margin) coin_outline();
      difference() {
        offset(delta=outline_width / 2, chamfer=true) without_slivers() placed_art(face, slot);
        offset(delta=-outline_width / 2, chamfer=true) without_slivers() placed_art(face, slot);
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
module image_solid(face, slot, cutter) {
  under = cutter ? GAP : 0;
  side = cutter ? space_around(face, slot) : 0;
  over = cutter ? EPS : 0;
  if (raised(face, slot)) raised_solid(face, slot);
  else if (slot == TEXT ? THROUGH_TEXT : THROUGH)
    difference() {
      translate([0, 0, -over]) linear_extrude(THICKNESS + 2 * over) offset(delta=side, chamfer=true) slot_area(face, slot);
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

color(body_color) difference() {
  linear_extrude(THICKNESS) coin_outline();
  voids();
  for (face = [0, 1], slot = marks_on(face))
    if (!raised(face, slot)) image_solid(face, slot, true);
}

for (face = [0, 1], slot = marks_on(face))
  if (style_of(face, slot) != "cutout")
    color(colour_of(face, slot)) difference() {
      image_solid(face, slot, false);
      // Raised artwork stands outside the coin, where only the holes reach: a pocket is the room it stands in.
      if (raised(face, slot)) holes(image_depth_of(face, slot));
      else voids();
    }
