"""Rules about the model's text that MakerWorld's customiser or this repository depend on."""

import re
from itertools import pairwise

from conftest import MODEL

ROOT = MODEL.parent
SOURCE = MODEL.read_text()
# MakerWorld labels each setting with its name, underscores as spaces, and shows the comment directly above.
PANEL = SOURCE.split("/* [Hidden] */", 1)[0]
# Label and description characters allowed, kept below the longest pair seen to stay on one line of the panel.
PANEL_LINE = 44


def settings() -> list[tuple[str, str, str]]:
    """Each setting in the panel as its name, the line directly above it and its widget comment."""
    lines = PANEL.splitlines()
    found = []
    for above, line in pairwise(lines):
        if match := re.fullmatch(r"(\w+) = .*?;(?: // (.*))?", line):
            found.append((match[1], above, match[2] or ""))
    assert found
    return found


def dropdown_ids() -> list[str]:
    match = re.search(r'^Coin = "\w+"; // \[(.*)\]$', SOURCE, re.M)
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


def test_every_setting_has_a_description_that_fits_beside_its_label() -> None:
    for name, above, _ in settings():
        assert above.startswith("// "), f"{name} has no description directly above it"
        assert len(name) + len(above.removeprefix("// ")) <= PANEL_LINE, f"{name}: {above}"


def test_every_label_reads_as_words() -> None:
    for name, _, widget in settings():
        assert name[0].isupper(), f"{name} would be labelled like code"
        assert "color" not in name.lower(), f"{name} is spelt the American way"
        # The font picker shows the name as written, underscores included.
        assert widget != "font" or "_" not in name, name


def test_no_section_repeats_its_settings_in_every_other() -> None:
    # The customiser copies the settings of a section called Global into all the others.
    assert "/* [Global] */" not in PANEL


def test_documents_name_only_settings_the_model_has() -> None:
    names = {name for name, _, _ in settings()}
    prefixes = "|".join(sorted({name.split("_")[0] for name in names if "_" in name}))
    documents = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md")), ROOT / "spike" / "RESULTS.md"]
    for document in documents:
        text = document.read_text()
        used = re.findall(r"-D '(\w+)=", text) + re.findall(
            rf"`((?:{prefixes})_\w+|\w+Font)(?:=[^`]*)?`", text
        )
        # The usage line names the form of the option, not a setting.
        assert set(used) - {"name"} <= names, (document.name, set(used) - names)
