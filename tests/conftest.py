import shutil
from pathlib import Path

import pytest

MODEL = Path(__file__).parent.parent / "trolley-coin-generator.scad"


@pytest.fixture
def model(tmp_path: Path) -> Path:
    """A private copy of the model; the engine only sees the directory that holds it."""
    return Path(shutil.copy(MODEL, tmp_path / MODEL.name))
