"""The denomination files: every preset is labelled, the set is complete, and the thickness holds."""

import re
from pathlib import Path

import denominations
import pytest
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


def test_each_preset_gets_one_file_per_finish_and_face() -> None:
    names = [name for name, _ in denominations.variants("gbp_1")]
    assert len(names) == len(set(names)) == len(denominations.FINISHES) * len(denominations.VALUE_FACES)
    assert all(re.fullmatch(r"gbp_1-[a-z-]+-value-(top|bottom)\.3mf", name) for name in names)


def test_the_value_and_the_symbol_sit_on_opposite_faces() -> None:
    config = denominations.settings("gbp_1", "inlaid", "bottom")
    assert (config["Bottom_text"], config["Top_text"]) == ("1", "£")


def test_raised_in_a_pocket_pairs_the_depths_with_one_setting_each() -> None:
    config = denominations.settings("gbp_1", "raised-in-pocket", "top")
    assert config["Top_text_depth"] == config["Bottom_text_depth"] == denominations.RELIEF
    assert "Pocket_depth" not in config, "the model sizes the pocket from the raised work"


@pytest.mark.parametrize("finish", ["inlaid", "sunk", "raised-in-pocket"])
def test_these_finishes_keep_the_coin_thickness(tmp_path: Path, finish: str) -> None:
    scad = tmp_path / denominations.MODEL.name
    scad.write_bytes(denominations.MODEL.read_bytes())
    defines: dict[str, Value] = dict(denominations.settings("eur_1", finish, "top"))

    done = render(scad, tmp_path / "coin.3mf", defines)

    meshes = read_3mf(done.output)
    assert not done.warnings
    assert min(m.bounds()[0][2] for m in meshes) == pytest.approx(0, abs=1e-3)
    assert max(m.bounds()[1][2] for m in meshes) == pytest.approx(thicknesses()["eur_1"], abs=1e-3)
