# Trolley Coin Generator

A customisable shopping trolley (cart) coin for MakerWorld's Parametric Model Maker, written in OpenSCAD. It is for people who print their own trolley coins: pick a real coin or enter your own, add holes and recesses, and put your own PNG or SVG artwork on it.

## Status

The model is under development: there is no `.scad` file to print from yet. What the repository holds today is the test harness that every feature of the model will be checked with, which runs a pinned OpenSCAD engine in Docker.

## Prerequisites

- [Git](https://git-scm.com/)
- [uv](https://docs.astral.sh/uv/getting-started/installation/), which installs the right Python for you
- [Docker](https://docs.docker.com/get-started/get-docker/), installed and running. OpenSCAD itself does not need to be installed.

## Install

```bash
git clone https://github.com/Mearman/trolley-coin-generator.git
cd trolley-coin-generator
uv sync
```

## Run the tests

```bash
uv run pytest
```

The first run downloads the OpenSCAD image, which takes longer than later runs. Success ends with a line reporting that the tests passed, with no failures.

On an Apple silicon or other ARM computer Docker picks the ARM build of the same image.

## Where to go next

- [`tests/openscad.py`](tests/openscad.py) names the engine image and shows how a model is rendered and its mesh checked.
- [`.github/workflows/ci.yml`](.github/workflows/ci.yml) is what runs on every pull request.

## Help

Open an [issue](https://github.com/Mearman/trolley-coin-generator/issues).

## Licence

[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](LICENSE).
