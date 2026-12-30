"""Check the software metadata without fixing the wording of the summary."""

import json
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_codemeta_license_and_description() -> None:
    metadata = json.loads((ROOT / "codemeta.json").read_text(encoding="utf-8"))
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    assert metadata["license"] == project["license"]
    description = metadata["description"].strip()
    assert description and not description.casefold().startswith("publication:")
