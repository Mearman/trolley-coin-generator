from pathlib import Path

from openscad_testkit import VERSION, read_3mf, render


def test_pinned_engine_renders_a_watertight_cube(tmp_path: Path) -> None:
    model = tmp_path / "cube.scad"
    model.write_text("echo(version=version()); cube(10);\n")

    result = render(model, tmp_path / "cube.3mf")

    year, month, day = (int(part) for part in VERSION.split("."))
    assert f"ECHO: version = [{year}, {month}, {day}]" in result.log
    (mesh,) = read_3mf(result.output)
    assert mesh.is_watertight()
    assert abs(mesh.volume() - 1000) < 1e-6
