"""A mistyped choice must stop the render rather than quietly produce a different coin."""

import re
from pathlib import Path

import pytest
from conftest import MODEL
from openscad_testkit import render

# Every setting the customiser offers as a list of named choices.
CHOICES = re.findall(r'^(\w+) = "\w+"; // \[\w+:', MODEL.read_text(), re.M)


def test_the_choices_are_found() -> None:
    assert {"coin", "image_layout", "top_source", "bottom_text_style"} <= set(CHOICES)


@pytest.mark.parametrize("setting", CHOICES)
def test_an_unknown_choice_is_refused(model: Path, setting: str) -> None:
    with pytest.raises(RuntimeError, match=f"unknown {'coin' if setting == 'coin' else setting}"):
        render(model, model.with_name("out.3mf"), {setting: "Nope"})
