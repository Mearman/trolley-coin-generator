"""Rendered coin sizes and outlines, checked against figures written down independently of the model."""

import math
from pathlib import Path

import pytest
from openscad_testkit import Mesh, Value, read_3mf, render

# Diameter (or constant width) and thickness as published; see docs/coin-sources.md.
ROUND = {
    "us_25c": (24.26, 1.75), "cad_25c": (23.88, 1.58), "eur_1": (23.25, 2.33), "eur_2": (25.75, 2.20),
    "eur_50c": (24.25, 2.38), "gbp_2": (28.4, 2.50), "chf_1": (23.20, 1.55), "chf_2": (27.40, 2.15),
    "pln_1": (23.0, 1.7), "pln_2": (21.5, 2.0), "pln_5": (24.0, 2.0), "sek_5": (23.75, 1.97),
    "sek_10": (20.5, 2.90), "dkk_10": (23.35, 2.3), "dkk_20": (27.0, 2.35), "nok_10": (24.0, 2.0),
    "nok_20": (27.5, 2.2), "czk_10": (24.5, 2.55), "huf_100": (23.8, 2.6), "aud_1": (25.00, 2.80),
    "aud_2": (20.50, 2.80), "nzd_1": (23.0, 2.74), "nzd_2": (26.5, 2.7), "cny_1": (22.25, 1.84),
    "cny_1_1999": (25.00, 1.85), "hkd_5": (27.0, 3.3), "twd_10": (26.0, 1.88), "krw_100": (24.0, 1.5),
    "krw_500": (26.5, 2.00), "jpy_100": (22.6, 1.7), "sgd_1": (24.65, 2.50), "zar_5": (26.0, 3.00),
    "aed_1": (24.0, 2.05),
}  # fmt: skip


# The artwork tests were written for the longest side across the face at 70% of the space inside the rim.
ACROSS_AT_70: dict[str, Value] = {
    "Top_fit": "across",
    "Bottom_fit": "across",
    "Top_size": 70,
    "Bottom_size": 70,
}


def build(model: Path, **defines: Value) -> Mesh:
    result = render(model, model.with_name("out.3mf"), ACROSS_AT_70 | defines)
    assert not result.warnings
    (mesh,) = read_3mf(result.output)
    assert mesh.is_watertight()
    return mesh


def size(mesh: Mesh) -> tuple[float, float, float]:
    low, high = mesh.bounds()
    return high[0] - low[0], high[1] - low[1], high[2] - low[2]


def radii(mesh: Mesh) -> list[float]:
    """Distance from the axis of every outline vertex on the bottom face."""
    return [math.hypot(x, y) for x, y, z in mesh.vertices if z == 0 and math.hypot(x, y) > 1]


def widths(mesh: Mesh) -> list[float]:
    """The caliper width of the outline in every direction, in half-degree steps."""
    result = []
    for step in range(360):
        angle = math.radians(step / 2)
        projected = [x * math.cos(angle) + y * math.sin(angle) for x, y, _ in mesh.vertices]
        result.append(max(projected) - min(projected))
    return result


@pytest.mark.parametrize("coin", ROUND)
def test_round_coin_has_its_published_size(model: Path, coin: str) -> None:
    diameter, thickness = ROUND[coin]

    mesh = build(model, Coin=coin)

    assert size(mesh) == pytest.approx((diameter, diameter, thickness), abs=1e-3)
    assert min(widths(mesh)) == pytest.approx(diameter, abs=0.01)


def test_uk_pound_has_twelve_sides_with_both_published_diameters(model: Path) -> None:
    mesh = build(model, Coin="gbp_1")

    assert size(mesh)[1:] == pytest.approx((23.03, 2.8), abs=1e-3)
    assert max(radii(mesh)) == pytest.approx(23.43 / 2, abs=1e-3)
    assert min(widths(mesh)) == pytest.approx(23.03, abs=1e-3)


@pytest.mark.parametrize(("coin", "width", "thickness"), [("gbp_20p", 21.4, 1.7), ("cad_1", 26.5, 1.95)])
def test_curved_coin_has_the_same_width_in_every_direction(
    model: Path, coin: str, width: float, thickness: float
) -> None:
    mesh = build(model, Coin=coin)

    assert min(widths(mesh)) == pytest.approx(width, abs=0.01)
    assert max(widths(mesh)) == pytest.approx(width, abs=0.01)
    assert max(radii(mesh)) - min(radii(mesh)) > 0.1, "a circle would also pass the width check"
    assert size(mesh)[2] == pytest.approx(thickness, abs=1e-3)


def test_malaysian_fifty_sen_has_nine_notches(model: Path) -> None:
    mesh = build(model, Coin="myr_50sen")

    ring = sorted(
        (math.atan2(y, x), math.hypot(x, y)) for x, y, z in mesh.vertices if z == 0 and math.hypot(x, y) > 1
    )
    inside = [radius < 22.65 / 2 - 0.05 for _, radius in ring]
    notches = sum(1 for index, notched in enumerate(inside) if notched and not inside[index - 1])
    assert notches == 9
    assert min(radius for _, radius in ring) == pytest.approx(22.65 / 2 - 0.3, abs=0.01)
    assert size(mesh)[2] == pytest.approx(1.92, abs=1e-3)


def test_corner_rounding_takes_the_corners_off_a_square(model: Path) -> None:
    square: dict[str, Value] = {
        "Coin": "custom", "Custom_shape": "polygon", "Custom_sides": 4,
        "Custom_diameter": 35, "Custom_flat_to_flat": 20, "Custom_thickness": 2,
    }  # fmt: skip

    sharp = build(model, **square)
    rounded = build(model, Corner_rounding=3, **square)

    # Each right-angled corner loses the area between a square of side r and its quarter circle.
    assert sharp.volume() - rounded.volume() == pytest.approx((4 - math.pi) * 3**2 * 2, rel=0.01)
    assert size(rounded) == pytest.approx(size(sharp), abs=1e-3)


def test_corner_rounding_keeps_the_flats_of_the_pound(model: Path) -> None:
    sharp = build(model, Coin="gbp_1")
    rounded = build(model, Coin="gbp_1", Corner_rounding=3)

    assert min(widths(rounded)) == pytest.approx(23.03, abs=0.01)
    assert rounded.volume() < sharp.volume()


def test_custom_polygon_uses_its_own_figures(model: Path) -> None:
    mesh = build(
        model, Coin="custom", Custom_shape="polygon", Custom_sides=8,
        Custom_diameter=30, Custom_flat_to_flat=24, Custom_thickness=3,
    )  # fmt: skip

    assert size(mesh)[1:] == pytest.approx((24, 3), abs=1e-3)
    assert max(radii(mesh)) <= 15.001


@pytest.mark.parametrize("canvas", [(40, 10), (10, 40)])
def test_custom_svg_outline_fits_its_longest_side(model: Path, canvas: tuple[int, int]) -> None:
    width, height = canvas
    model.with_name("default.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" '
        f'viewBox="0 0 {width} {height}"><rect width="{width}" height="{height}"/></svg>'
    )

    mesh = build(model, Coin="custom", Custom_shape="svg", Custom_diameter=28)

    assert size(mesh)[:2] == pytest.approx((28 * width / 40, 28 * height / 40), abs=0.01)


def test_even_sided_curve_is_refused(model: Path) -> None:
    with pytest.raises(RuntimeError, match="odd number of sides"):
        build(model, Coin="custom", Custom_shape="curve", Custom_sides=8)
