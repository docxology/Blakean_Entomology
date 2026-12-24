"""Synthetic positive and refusing controls for the public reader stager."""

import hashlib
import json
import sys
from pathlib import Path
from zipfile import ZipFile

import pytest

STAGE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(STAGE))
from tools.stage_published_reader import stage  # noqa: E402

FILENAME = "Blakean_Entomology-1.0.0-rendering-inputs.zip"


def bundle_members() -> dict[str, bytes]:
    return {
        "paper/manuscript/00_frontmatter.md": (
            b"# Front matter\n\n"
            b"![Fly recto](../figures/fly.jpg){#fig:fly}\n\n"
            b"Retained at 12 pages.\n"
        ),
        "paper/manuscript/10_article.md": (
            b"## Article\n\n![Dream recto](../figures/dream.jpg){#fig:dream}\n"
        ),
        "paper/manuscript/preamble.md": b"# Preamble\n",
        "paper/manuscript/references.bib": b"@book{fixture, title={Fixture}}\n",
        "paper/manuscript/config.yaml": json.dumps(
            {
                "paper": {
                    "title": "Original title",
                    "subtitle": "Original subtitle",
                    "version": "0.9",
                    "cover": {"image": "cover.jpg"},
                }
            }
        ).encode(),
        "paper/output/figures/fly.jpg": b"fly-image",
        "paper/output/figures/dream.jpg": b"dream-image",
        "paper/output/figures/cover.jpg": b"cover-image",
    }


def publish(
    root: Path, members: dict[str, bytes], manifest: dict[str, str] | None = None
) -> tuple[Path, str]:
    manifest = manifest or {name: hashlib.sha256(raw).hexdigest() for name, raw in members.items()}
    root.mkdir(parents=True, exist_ok=True)
    archive = root / FILENAME
    with ZipFile(archive, "w") as package:
        package.writestr("BUNDLE-MANIFEST.json", json.dumps(manifest))
        for name, raw in members.items():
            package.writestr(name, raw)
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    (root / "research").mkdir(parents=True, exist_ok=True)
    (root / "research/publication-20261103.json").write_text(
        json.dumps(
            {
                "release_tag": "v1.0.0",
                "assets": {FILENAME: {"sha256": digest, "bytes": archive.stat().st_size}},
            }
        )
    )
    return archive, digest


def test_valid_archive_stages_manuscript_registry_and_retained_values(tmp_path: Path) -> None:
    root = tmp_path / "root"
    archive, digest = publish(root, bundle_members())
    stage(root, archive, digest)
    output = root / "output"
    assert (output / "manuscript/00_frontmatter.md").is_file()
    config = (output / "manuscript/config.yaml").read_text(encoding="utf-8")
    assert config.startswith("# Generated manuscript ordering\n")
    paper = json.loads(config.split("\n", 1)[1])["paper"]
    assert paper["title"] == "Blakean Entomology"
    assert paper["version"] == "1.0.0"
    registry = json.loads((output / "figures/figure_registry.json").read_text(encoding="utf-8"))
    assert registry["schema_version"] == 1
    assert [figure["label"] for figure in registry["figures"]] == ["fig:fly", "fig:dream"]
    assert all(figure["alt_text"] for figure in registry["figures"])
    assert (output / "figures/cover.jpg").is_file()
    assert (output / "data/retained-reader-values.csv").is_file()
    with pytest.raises(FileExistsError):
        stage(root, archive, digest)


def test_wrong_archive_pin_or_size_refuses(tmp_path: Path) -> None:
    root = tmp_path / "root"
    archive, digest = publish(root, bundle_members())
    with pytest.raises(ValueError, match="caller pin"):
        stage(root, archive, "0" * 64)
    receipt_path = root / "research/publication-20261103.json"
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    receipt["assets"][FILENAME]["bytes"] += 1
    receipt_path.write_text(json.dumps(receipt), encoding="utf-8")
    with pytest.raises(ValueError, match="caller pin"):
        stage(root, archive, digest)


def test_extra_zip_member_refuses(tmp_path: Path) -> None:
    root = tmp_path / "root"
    members = bundle_members()
    members["paper/manuscript/extra.md"] = b"unlisted"
    manifest = {
        name: hashlib.sha256(raw).hexdigest()
        for name, raw in members.items()
        if name != "paper/manuscript/extra.md"
    }
    archive, digest = publish(root, members, manifest)
    with pytest.raises(ValueError, match="ZIP members differ from manifest"):
        stage(root, archive, digest)


def test_altered_member_bytes_refuse(tmp_path: Path) -> None:
    root = tmp_path / "root"
    members = bundle_members()
    manifest = {name: hashlib.sha256(raw).hexdigest() for name, raw in members.items()}
    manifest["paper/manuscript/preamble.md"] = "0" * 64
    archive, digest = publish(root, members, manifest)
    with pytest.raises(ValueError, match="ZIP member differs from manifest"):
        stage(root, archive, digest)


def test_referenced_figure_absent_from_archive_refuses(tmp_path: Path) -> None:
    root = tmp_path / "root"
    members = bundle_members()
    members["paper/manuscript/10_article.md"] = b"![Missing](../figures/missing.jpg){#fig:miss}\n"
    archive, digest = publish(root, members)
    with pytest.raises(KeyError):
        stage(root, archive, digest)
