// Throwaway-geometry experiments that settle how the model may be built. Run with spike/run.py.
experiment = "calibrate";
image = "a.png";
image2 = "a.png";
drawing = "layers.svg";
layer_name = "colour1";
centred = true;
faces = 1;
levels = 3;
gap = 0;

$fn = 128;
eps = 0.01;
R = 11.625;
T = 2.33;
depth = 0.8;
S = 20;

// Pixels darker than `t` (0 to 1). The slice is wrongly empty when no pixel is lighter than about the threshold, because the solid then floats above z=0.
module dark(file, t)
  projection(cut=true) translate([0, 0, 100 * t - 100 / 255]) surface(file=file, center=true, invert=true);

// The same mask taken as the shadow of everything above z=0, which does not depend on where the solid's base is.
module dark_shadow(file, t)
  projection() intersection() {
    translate([0, 0, 100 * t - 100 / 255]) surface(file=file, center=true, invert=true);
    translate([-2000, -2000, 0]) cube([4000, 4000, 200]);
  }

// The whole canvas of an image, whatever its pixels are.
module canvas(file) projection() hull() surface(file=file, center=true, invert=true);

// Scale child 1 by the factor that fits child 0 (centred on the origin) into a square of side `side`.
module fit_frame(side)
  projection(cut=true) translate([0, 0, -0.5]) resize([side, side, 0]) union() {
    linear_extrude(1) children(1);
    for (i = [0:3]) translate([0, 0, 2 + 2 * i]) rotate(i * 90) linear_extrude(1) children(0);
  }

module art(file, t)
  intersection() {
    circle(r=R - 1.5);
    fit_frame(S) {
      canvas(file);
      offset(delta=0.01) dark(file, t);
    }
  }

module on_face(face, d, grow = 0) {
  if (face == 0) translate([0, 0, T - d]) linear_extrude(d + grow) children();
  else translate([0, 0, -grow]) linear_extrude(d + grow) mirror([1, 0, 0]) children();
}

module two_tone(through) {
  color("#c0c0c0") difference() {
    cylinder(r=R, h=T);
    if (through) translate([0, 0, -eps]) linear_extrude(T + 2 * eps) offset(delta=gap) square(8, center=true);
    else translate([0, 0, T - depth - gap]) linear_extrude(depth + gap + eps) offset(delta=gap) square(8, center=true);
  }
  color("#000000")
    if (through) linear_extrude(T) square(8, center=true);
    else translate([0, 0, T - depth]) linear_extrude(depth) square(8, center=true);
}

if (experiment == "calibrate") {
  difference() {
    union() for (i = [0:7], j = [0:7]) translate([i * 3, j * 3, 0]) sphere(r=2.2, $fn=96);
    cube([10, 10, 10]);
  }
}
if (experiment == "inlay") two_tone(false);
if (experiment == "through") two_tone(true);
if (experiment == "mask")
  difference() {
    cylinder(r=R, h=T);
    on_face(0, depth, eps) art(image, 0.5);
    if (faces == 2) on_face(1, depth, eps) art(image2, 0.5);
  }
// `levels` nested thresholds, darker cut deeper: brightness bands and stepped relief share this shape.
if (experiment == "levels")
  difference() {
    cylinder(r=R, h=T);
    for (face = [0:faces - 1], k = [1:levels])
      on_face(face, depth * k / levels, eps) art(face == 0 ? image : image2, 1 - k / (levels + 1));
  }
if (experiment == "mask2d") dark(image, 0.5);
if (experiment == "fit") linear_extrude(1) fit_frame(S) { canvas(image); dark(image, 0.5); }
if (experiment == "full-cut") linear_extrude(1) dark(image, 0.5);
if (experiment == "full-shadow") linear_extrude(1) dark_shadow(image, 0.5);
if (experiment == "layer") linear_extrude(1) import(drawing, layer=layer_name, center=centred);
if (experiment == "whole") linear_extrude(1) import(drawing, center=centred);

// Each stage of the single-face pipeline on its own, to find where the time goes.
module staged(stage) {
  if (stage == "cut") dark(image, 0.5);
  if (stage == "canvas") canvas(image);
  if (stage == "offset") offset(delta=0.01) dark(image, 0.5);
  if (stage == "fit") fit_frame(S) { canvas(image); dark(image, 0.5); }
  if (stage == "fit-plain") fit_frame(S) { square(640, center=true); dark(image, 0.5); }
  if (stage == "scale") scale(S / 640) dark(image, 0.5);
  if (stage == "fit-ink") fit_frame(S) { hull() dark(image, 0.5); dark(image, 0.5); }
  if (stage == "scale-clip") intersection() { circle(r=R - 1.5); scale(S / 640) dark(image, 0.5); }
}
stage = "cut";
if (experiment == "stage") linear_extrude(1) staged(stage);
if (experiment == "scaled-face")
  difference() {
    cylinder(r=R, h=T);
    on_face(0, depth, eps) intersection() { circle(r=R - 1.5); scale(S / 640) dark(image, 0.5); }
  }
if (experiment == "ink-face")
  difference() {
    cylinder(r=R, h=T);
    for (face = [0:faces - 1])
      on_face(face, depth, eps)
        intersection() { circle(r=R - 1.5); fit_frame(S) { hull() dark(image, 0.5); offset(delta=0.01) dark(image, 0.5); } }
  }
// Bands framed by the widest mask, so every band shares one scale.
if (experiment == "ink-levels")
  difference() {
    cylinder(r=R, h=T);
    for (face = [0:faces - 1], k = [1:levels])
      on_face(face, depth * k / levels, eps)
        intersection() {
          circle(r=R - 1.5);
          fit_frame(S) { hull() dark(image, levels / (levels + 1)); offset(delta=0.01) dark(image, 1 - k / (levels + 1)); }
        }
  }
