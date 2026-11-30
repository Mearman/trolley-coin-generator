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

/* [Hidden] */
$fn = 128;
// Overshoot that keeps a cutter from sharing a face with what it cuts.
EPS = 0.01;
// The least material left under pockets and between a hole and any edge.
MIN_FLOOR = 0.4;
MIN_WALL = 1.2;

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

RECESS_TOP = recess_faces == "top" || recess_faces == "both";
RECESS_BOTTOM = recess_faces == "bottom" || recess_faces == "both";
RECESS_DEPTH = min(recess_depth, (THICKNESS - MIN_FLOOR) / (recess_faces == "both" ? 2 : 1));

if (hole_shape == "circle" && HOLE_DIAMETER < hole_diameter)
  echo(str("Centre hole diameter reduced to ", HOLE_DIAMETER, " mm to keep a wall"));
if (hole_shape == "outline" && HOLE_INSET > hole_inset)
  echo(str("Centre hole ring widened to ", HOLE_INSET, " mm to clear the keyring hole"));
if (recess_faces != "off" && RECESS_DEPTH < recess_depth)
  echo(str("Recess depth reduced to ", RECESS_DEPTH, " mm to keep a floor"));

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

module voids() {
  translate([0, 0, -EPS]) linear_extrude(THICKNESS + 2 * EPS) hole_shapes();
  if (RECESS_TOP) translate([0, 0, THICKNESS - RECESS_DEPTH]) linear_extrude(RECESS_DEPTH + EPS) recess_shape_2d();
  if (RECESS_BOTTOM) translate([0, 0, -EPS]) linear_extrude(RECESS_DEPTH + EPS) recess_shape_2d();
}

color(body_color) difference() {
  linear_extrude(THICKNESS) coin_outline();
  voids();
}
