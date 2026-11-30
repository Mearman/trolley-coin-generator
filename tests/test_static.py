"""Rules about the model's text that MakerWorld's customiser or this repository depend on."""

import re

from conftest import MODEL

ROOT = MODEL.parent
SOURCE = MODEL.read_text()


def dropdown_ids() -> list[str]:
    match = re.search(r'^coin = "\w+"; // \[(.*)\]$', SOURCE, re.M)
    assert match
    return [option.split(":")[0] for option in match.group(1).split(", ")]


def table_ids() -> list[str]:
    table = SOURCE.split("PRESETS = [", 1)[1].split("\n];", 1)[0]
    return re.findall(r'^\s*\["(\w+)"', table, re.M)


def documented_ids() -> list[str]:
    return re.findall(r"^\| `(\w+)` \|", (ROOT / "docs" / "coin-sources.md").read_text(), re.M)


def test_dropdown_table_and_sources_name_the_same_coins() -> None:
    assert dropdown_ids() == [*table_ids(), "custom"]
    assert documented_ids() == table_ids()


def test_every_parameter_precedes_the_first_brace() -> None:
    parameters = SOURCE.split("/* [Hidden] */", 1)[0]
    assert "{" not in re.sub(r"//.*", "", parameters)


def test_upload_parameters_use_the_exact_form_makerworld_recognises() -> None:
    uploads = [line for line in SOURCE.splitlines() if re.search(r'"default\.(png|svg)"', line)]
    assert uploads
    for line in uploads:
        assert re.fullmatch(r'\w+ = "default\.(png|svg)";', line), line


def test_the_model_is_self_contained_and_free_of_debug_modifiers() -> None:
    code = re.sub(r"//.*", "", SOURCE)
    assert not re.search(r"^\s*(include|use)\s*<", code, re.M)
    assert not re.search(r"^\s*[#%!*]\s*\w+\s*\(", code, re.M)
