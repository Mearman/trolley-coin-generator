"""The release pictures: a name for every face of every preset, and one sheet that holds them all."""

from pathlib import Path

import previews
from denominations import FACES
from PIL import Image


def test_each_preset_has_a_picture_per_face_with_its_own_name() -> None:
    names = [previews.picture_name(preset, face) for preset in FACES for face in previews.FACES_SEEN]
    assert len(names) == len(set(names)) == len(FACES) * len(previews.FACES_SEEN)


def test_the_contact_sheet_holds_every_preset_in_a_grid(tmp_path: Path) -> None:
    for preset in FACES:
        for face in previews.FACES_SEEN:
            Image.new("RGB", (previews.SIZE, previews.SIZE), "grey").save(
                tmp_path / previews.picture_name(preset, face)
            )

    previews.contact_sheet(tmp_path, tmp_path / "sheet.png")

    rows = -(-len(FACES) // previews.COLUMNS)
    with Image.open(tmp_path / "sheet.png") as sheet:
        assert sheet.size == (
            previews.COLUMNS * previews.SIZE * len(previews.FACES_SEEN),
            rows * (previews.SIZE + previews.LABEL),
        )
