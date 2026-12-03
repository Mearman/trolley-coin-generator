"""The denomination files: every preset is labelled, the set is complete, and the thickness holds."""

import re
from pathlib import Path

import denominations
import emoji_font
import pytest
from artwork import coloured
from openscad_testkit import Value, read_3mf, render
from test_static import SOURCE, dropdown_ids


def thicknesses() -> dict[str, float]:
    table = SOURCE.split("PRESETS = [", 1)[1].split("\n];", 1)[0]
    return {
        match[0]: float(match[1])
        for match in re.findall(r'^\s*\["(\w+)", "\w+", [^,]+, [^,]+, [^,]+, ([\d.]+)\]', table, re.M)
    }


def test_every_preset_is_labelled_and_nothing_else_is() -> None:
    assert list(denominations.FACES) == [i for i in dropdown_ids() if i != "custom"]


def test_every_label_has_a_value_and_a_symbol() -> None:
    for preset, (value, symbol) in denominations.FACES.items():
        assert value.isdigit(), preset
        assert symbol and not symbol.isdigit(), preset


def test_each_preset_gets_one_file_per_finish_and_layout() -> None:
    names = [name for name, _ in denominations.variants("gbp_1")]
    pairs = [
        (finish, layout)
        for finish in denominations.FINISHES
        for layout in denominations.LAYOUTS
        if denominations.compatible(finish, layout)
    ]
    assert len(names) == len(set(names)) == len(pairs)
    assert all(re.fullmatch(r"gbp_1-[a-z-]+-(value|symbol|trolley)-[a-z-]+\.3mf", name) for name in names)


def test_plain_raised_work_is_not_offered() -> None:
    assert "raised" not in denominations.FINISHES


def test_every_finish_but_the_raised_one_comes_with_and_without_a_pocket() -> None:
    plain = [name for name in denominations.FINISHES if "pocket" not in name]
    assert plain
    for name in plain:
        config = denominations.settings("gbp_1", f"{name}-pocket", "value-one")
        assert config["Pocket_faces"] == "top"
        assert "Pocket_faces" not in denominations.settings("gbp_1", name, "value-one")
        assert (
            config["Top_text_depth"] == denominations.settings("gbp_1", name, "value-one")["Top_text_depth"]
        )


def test_a_pocket_is_cut_on_each_marked_face_only() -> None:
    both = denominations.settings("gbp_1", "raised-in-pocket", "value-both")
    one = denominations.settings("gbp_1", "raised-in-pocket", "value-one")
    assert both["Pocket_faces"] == "both"
    assert one["Pocket_faces"] == "top"
    assert "Bottom_text" not in one, "the other face is left plain"
    assert "Pocket_faces" not in denominations.settings("gbp_1", "inlaid", "value-one")


@pytest.mark.parametrize("finish", denominations.THROUGH)
def test_through_finishes_cut_the_top_text_through_and_need_a_free_bottom(finish: str) -> None:
    config = denominations.settings("gbp_1", finish, "trolley-one")
    assert config["Top_text_right_through"] is True
    assert "Bottom_text" not in config
    with pytest.raises(ValueError, match="one-sided"):
        denominations.settings("gbp_1", finish, "value-both")
    assert not any(finish in name for name, _ in denominations.variants("gbp_1", ("value-both",)))


def test_a_mixed_layout_puts_the_value_on_the_named_face() -> None:
    config = denominations.settings("gbp_1", "inlaid", "value-bottom")
    assert (config["Bottom_text"], config["Top_text"]) == ("1", "£")
    trolley = denominations.settings("gbp_1", "inlaid", "value-top-trolley")
    assert (trolley["Top_text"], trolley["Bottom_text"]) == ("1", denominations.TROLLEY_GLYPH)


@pytest.mark.parametrize("layout", ["value-both", "symbol-both", "trolley-both"])
def test_a_both_layout_repeats_one_design_on_each_face(layout: str) -> None:
    config = denominations.settings("gbp_1", "inlaid", layout)
    for key in ("_text", "_text_height", "_text_colour", "_text_finish", "_text_depth", "Font"):
        top, bottom = config[f"Top{key}"], config[f"Bottom{key}"]
        assert top == bottom, key


def test_only_the_trolley_layouts_use_the_emoji_font() -> None:
    for layout in denominations.LAYOUTS:
        config = denominations.settings("gbp_1", "inlaid", layout)
        uses = emoji_font.FAMILY in (config.get("TopFont"), config.get("BottomFont"))
        assert uses == denominations.needs_emoji_font(layout) == ("trolley" in layout), layout


def test_raised_in_a_pocket_pairs_the_depths_with_one_setting_each() -> None:
    config = denominations.settings("gbp_1", "raised-in-pocket", "value-top")
    assert config["Top_text_depth"] == config["Bottom_text_depth"] == denominations.RELIEF
    assert "Pocket_depth" not in config, "the model sizes the pocket from the raised work"


@pytest.mark.parametrize(
    "finish", [name for name in denominations.FINISHES if not name.startswith("through")]
)
@pytest.mark.parametrize("layout", ["value-top", "value-both", "trolley-both", "value-one"])
def test_these_finishes_keep_the_coin_thickness(tmp_path: Path, finish: str, layout: str) -> None:
    scad = tmp_path / denominations.MODEL.name
    scad.write_bytes(denominations.MODEL.read_bytes())
    if denominations.needs_emoji_font(layout):
        (tmp_path / "NotoEmoji.ttf").write_bytes(emoji_font.fetch().read_bytes())
    defines: dict[str, Value] = dict(denominations.settings("eur_1", finish, layout))

    done = render(scad, tmp_path / "coin.3mf", defines)

    meshes = read_3mf(done.output)
    assert not done.warnings
    assert min(m.bounds()[0][2] for m in meshes) == pytest.approx(0, abs=1e-3)
    assert max(m.bounds()[1][2] for m in meshes) == pytest.approx(thicknesses()["eur_1"], abs=1e-3)


@pytest.mark.parametrize("layout", denominations.STRAIGHT)
def test_a_straight_layout_copies_the_top_without_mirroring_it(layout: str) -> None:
    config = denominations.settings("gbp_1", "inlaid", layout)
    assert config["Mirror_bottom"] is False
    assert config["Top_text"] == config["Bottom_text"]
    for other in ("value-both", "value-one"):
        assert "Mirror_bottom" not in denominations.settings("gbp_1", "inlaid", other)


def test_the_trolley_is_drawn_not_a_missing_glyph_box(tmp_path: Path) -> None:
    paths = denominations.render_preset("eur_1", tmp_path / "out", ("trolley-one",))
    [path] = [p for p in paths if p.name == "eur_1-inlaid-trolley-one.3mf"]

    [mesh] = read_3mf(path)
    ink = coloured(mesh, denominations.INK)
    xs = [x for shell in ink for x, _, _ in shell.vertices]
    ys = [y for shell in ink for _, y, _ in shell.vertices]
    box = (max(xs) - min(xs)) * (max(ys) - min(ys)) * denominations.RELIEF
    assert sum(shell.volume() for shell in ink) < 0.5 * box, "a filled box means the font was not found"


@pytest.mark.parametrize("layout", ["value-top", "value-both", "value-one"])
def test_sunk_floor_is_sunk_with_a_thin_layer_of_ink_at_the_bottom(layout: str) -> None:
    config = denominations.settings("gbp_1", "sunk-floor", layout)
    assert config["Top_text_finish"] == "cutout"
    assert config["Top_text_floor"] == denominations.FLOORED["sunk-floor"]
    assert config["Top_text_floor_colour"] == denominations.INK
