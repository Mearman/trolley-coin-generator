// Trolley Coin Generator, https://github.com/Mearman/trolley-coin-generator
// Licensed CC BY-NC-SA 4.0. Dimensions are millimetres; sources are listed in docs/coin-sources.md.

/* [Coin] */
// Which coin the token matches
coin = "gbp_1"; // [us_25c:US quarter, cad_1:Canada 1 dollar, cad_25c:Canada 25 cents, eur_1:Euro 1, eur_2:Euro 2, eur_50c:Euro 50 cent, gbp_1:UK 1 pound, gbp_20p:UK 20 pence, gbp_2:UK 2 pounds, chf_1:Swiss 1 franc, chf_2:Swiss 2 francs, pln_1:Poland 1 zloty, pln_2:Poland 2 zlote, pln_5:Poland 5 zlotych, sek_5:Sweden 5 kronor, sek_10:Sweden 10 kronor, dkk_10:Denmark 10 kroner, dkk_20:Denmark 20 kroner, nok_10:Norway 10 kroner, nok_20:Norway 20 kroner, czk_10:Czech 10 korun, huf_100:Hungary 100 forint, aud_1:Australia 1 dollar, aud_2:Australia 2 dollars, nzd_1:New Zealand 1 dollar, nzd_2:New Zealand 2 dollars, cny_1:China 1 yuan (2019), cny_1_1999:China 1 yuan (1999), hkd_5:Hong Kong 5 dollars, twd_10:Taiwan 10 dollars, krw_100:Korea 100 won, krw_500:Korea 500 won, jpy_100:Japan 100 yen, sgd_1:Singapore 1 dollar, myr_50sen:Malaysia 50 sen, zar_5:South Africa 5 rand, aed_1:UAE 1 dirham, custom:Custom coin]
// Colour of the coin
body_color = "#C0C0C0"; // color
// Rounds the corners of coins that are not circles
corner_rounding = 0; // [0:0.1:3]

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

/* [Hidden] */
$fn = 128;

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

color(body_color) linear_extrude(THICKNESS) coin_outline();
