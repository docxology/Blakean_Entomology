"""Declared runtime dependencies cover the publication and figure imports."""

import tomllib
from pathlib import Path

from blakean_entomology import geometry_plotting, publication, publication_canvas


def test_runtime_dependencies_declare_publication_and_figure_packages() -> None:
    project = tomllib.loads(
        (Path(__file__).resolve().parents[1] / "pyproject.toml").read_text(encoding="utf-8")
    )
    declared = {
        item.split(";")[0].split(">=")[0].split("==")[0].split("<")[0].strip().lower()
        for item in project["project"]["dependencies"]
    }
    assert {"pillow", "matplotlib"} <= declared
    assert publication is not None
    assert publication_canvas is not None
    assert geometry_plotting is not None
