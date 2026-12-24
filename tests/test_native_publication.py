"""Real-file native custody and measured graphical publication, without mocks."""

import configparser
import csv
import hashlib
import shutil
from pathlib import Path

import pytest
from test_application import inputs as inputs
from test_taxonomy import STAGE
from test_visual_assets import admitted_visuals as admitted_visuals
from test_visual_assets import visual_inputs as visual_inputs

from blakean_entomology.atlas import atlas_from_passages
from blakean_entomology.atlas_models import AtlasReceipt
from blakean_entomology.composition import CompositionAudit, CompositionContrast
from blakean_entomology.core import analyze, digest, load_run, review
from blakean_entomology.models import Decision, ReviewDecision
from blakean_entomology.publication_contract import NativeRequest, PinnedInput
from blakean_entomology.publication_custody import checked_member, output_member
from blakean_entomology.publication_data import (
    CompositionSidecar,
    CoverObject,
    DataPin,
    Provenance,
    load_abstract_data,
    pinned_bytes,
)
from blakean_entomology.publication_transport_models import Member, PublicationError
from blakean_entomology.publication_wire import read_transport
from blakean_entomology.review_contexts import ContextAudit, summarize_contexts
from blakean_entomology.workflows import load_pinned_bundle


def pin(path: Path) -> PinnedInput:
    return PinnedInput(path=path, sha256=digest(path.read_bytes()))


@pytest.fixture
def abstract_request(inputs, admitted_visuals, tmp_path: Path) -> NativeRequest:
    bundle, corpus_pin, spec, run = inputs
    _ = analyze(bundle, corpus_pin, spec, run)
    run_sha = digest((run / "run.json").read_bytes())
    _receipt, _summary, hits = load_run(run, run_sha)
    chosen = next(h for h in hits if h.passage_id == "p1")
    decisions = tmp_path / "decisions.jsonl"
    decisions.write_text(
        ReviewDecision(
            run_sha256=run_sha,
            hit_id=chosen.hit_id,
            decision=Decision.ANIMAL_LITERAL,
            reviewer="Synthetic reviewer",
            rationale="Synthetic publication binding control",
            verification_locator="Synthetic fixture",
        ).model_dump_json()
        + "\n"
    )
    summary = review(run, decisions, run_sha)
    snapshot = load_pinned_bundle(bundle, corpus_pin)
    atlas = atlas_from_passages(
        snapshot.passages, spec, corpus_pin, "a" * 64, summary.model_dump_json().encode()
    )
    directory = tmp_path / "prepared"
    assets = directory / "assets"
    assets.mkdir(parents=True)
    for source in admitted_visuals.directory.iterdir():
        if source.is_file():
            shutil.copy2(source, assets / source.name)
    atlas_path = tmp_path / "atlas.json"
    atlas_path.write_text(atlas.model_dump_json())
    (assets / "context-review.json").write_text(
        summarize_contexts(run, decisions, run_sha).model_dump_json()
    )
    composition = CompositionAudit(
        category_ids=("ant",),
        source_units=1,
        tokens=2,
        work_groups=1,
        nonempty_name_work_groups=1,
        name_category_candidates=2,
        pooled_vs_equal_nonempty_tv=0,
        categories=(
            CompositionContrast(
                category="ant",
                candidates=2,
                exact_text_candidates=2,
                matched_units=1,
                positive_work_groups=1,
                pooled_share=1.0,
                equal_nonempty_group_share=1.0,
                difference_percentage_points=0,
                minimum_groups_for_half=1,
                minimum_groups_for_four_fifths=1,
                effective_groups=1.0,
            ),
        ),
        omissions=(),
    )
    composition_path = tmp_path / "composition.json"
    composition_path.write_text(composition.model_dump_json())
    composition_raw = composition_path.read_bytes()
    (assets / "02-composition-influence.json").write_text(
        CompositionSidecar(
            atlas_sha256=digest(atlas_path.read_bytes()),
            data=(
                DataPin(
                    name="composition.json",
                    sha256=digest(composition_raw),
                    size=len(composition_raw),
                ),
            ),
        ).model_dump_json()
    )
    cover_raw = b"synthetic cover"
    cover = tmp_path / "cover.jpg"
    cover.write_bytes(cover_raw)
    provenance = Provenance(
        objects=(
            CoverObject.model_validate(
                {
                    "id": "fixture",
                    "accession": "fixture",
                    "title": "fixture",
                    "work": "fixture",
                    "copy": "fixture",
                    "catalogue_date": "2026",
                    "creator": "fixture",
                    "credit": "fixture",
                    "source": "https://example.org",
                    "rights": "fixture",
                    "images": {
                        "museum_recto": {
                            "sha256": digest(cover_raw),
                            "bytes": len(cover_raw),
                        }
                    },
                }
            ),
        ),
        current_selected_original_objects=1,
    )
    provenance_path = tmp_path / "cover-provenance.json"
    provenance_path.write_text(provenance.model_dump_json(by_alias=True))
    prepared = directory / "preparation.json"
    prepared.write_text("{}")
    config = tmp_path / "config.yaml"
    config.write_text("{}")
    preamble = tmp_path / "preamble.md"
    preamble.write_text("")
    web_css = tmp_path / "web.css"
    web_css.write_text("")
    return NativeRequest(
        prepared=pin(prepared),
        atlas=pin(atlas_path),
        composition=pin(composition_path),
        casebook=pin(STAGE / "research/reading-ledger-advancement-v1.json"),
        cover=pin(cover),
        cover_provenance=pin(provenance_path),
        config=pin(config),
        preamble=pin(preamble),
        web_css=pin(web_css),
    )


def test_abstract_data_binds_context_audit_to_atlas_historical_review(abstract_request) -> None:
    data = load_abstract_data(abstract_request)
    historical = data.atlas.historical_review
    assert historical is not None
    assert data.context.run_sha256 == historical.run_sha256
    assert data.context.decisions_sha256 == historical.decisions_sha256
    assert data.context.summary.candidate_hits == historical.candidate_hits
    assert data.context.summary.reviewed_hits == historical.reviewed_hits
    assert data.context.summary.unreviewed_hits == historical.unreviewed_hits
    # When only the decisions identity changes while every aggregate count holds.
    path = abstract_request.prepared.path.parent / "assets/context-review.json"
    original = path.read_bytes()
    audit = ContextAudit.model_validate_json(original)
    path.write_text(audit.model_copy(update={"decisions_sha256": "f" * 64}).model_dump_json())
    with pytest.raises(PublicationError, match="abstract_review_binding"):
        _ = load_abstract_data(abstract_request)
    path.write_bytes(original)
    # When the atlas has no historical review epoch at all.
    atlas = AtlasReceipt.model_validate_json(abstract_request.atlas.path.read_bytes())
    stripped = atlas.model_copy(
        update={"historical_review": None, "historical_review_summary_sha256": None}
    )
    missing = abstract_request.atlas.path.parent / "atlas-without-review.json"
    missing.write_text(stripped.model_dump_json())
    changed = abstract_request.model_copy(update={"atlas": pin(missing)})
    with pytest.raises(PublicationError, match="abstract_review_binding"):
        _ = load_abstract_data(changed)


@pytest.mark.parametrize("failure", ("hash", "missing", "symlink"))
def test_pinned_source_refuses_real_file_changes(tmp_path, failure) -> None:
    # Given a trusted source digest.
    path = tmp_path / "input"
    path.write_bytes(b"original")
    pin = PinnedInput(path=path, sha256=hashlib.sha256(b"original").hexdigest())
    match failure:
        case "hash":
            path.write_bytes(b"changed")
        case "missing":
            pin = pin.model_copy(update={"path": tmp_path / "absent"})
        case "symlink":
            link = tmp_path / "link"
            link.symlink_to(path)
            pin = pin.model_copy(update={"path": link})
    # When the source boundary is read.
    with pytest.raises(PublicationError):
        _ = pinned_bytes(pin)
    # Then the invocation source remains explicit; no replacement is written.
    assert path.exists()


@pytest.mark.parametrize(
    "name", ("../escape", "/absolute", "", "a/../../escape", ".", "./a", "a//b", "a\\b", "a/./b")
)
def test_relative_member_refuses_escape(name) -> None:
    # Given an unsafe relative-path request.
    # When constructing the native transport member.
    with pytest.raises(PublicationError):
        _ = Member(name, 1, "a" * 64)
    # Then the boundary rejects it before any file operation.


def test_actual_member_control_rejects_changed_bytes(tmp_path) -> None:
    # Given a closed actual file receipt.
    path = tmp_path / "member"
    path.write_bytes(b"retained")
    record = output_member(path, tmp_path)
    checked_member(tmp_path, record)
    path.write_bytes(b"mutated")
    # When the same receipt is re-admitted.
    with pytest.raises(PublicationError):
        checked_member(tmp_path, record)
    # Then the stale receipt cannot qualify the changed source.


def write_transport(root: Path, row: tuple[str, ...]) -> str:
    """Create actual native transport files without a fabricated runtime."""
    with (root / "native-wire.csv").open("w", newline="") as stream:
        csv.writer(stream).writerow(row)
    (root / "native-stage.json").write_text("{}")
    (root / "manuscript_variables.csv").write_text("PAPER_TITLE,Fixture\n")
    config = configparser.ConfigParser()
    config["native"] = {
        "template_commit": "efce6d6f5b3c4e8e2bbf92d8250855a0a9389ae8",
        "sdk_commit": "45171a099a6a658c52ab689501de646a28485653",
        "source_date_epoch": "1793318400",
        "source_order": "00_frontmatter.md,10_article.md",
        "wire_sha256": hashlib.sha256((root / "native-wire.csv").read_bytes()).hexdigest(),
        "stage_sha256": hashlib.sha256((root / "native-stage.json").read_bytes()).hexdigest(),
    }
    with (root / "native-transport.ini").open("w") as stream:
        config.write(stream)
    return hashlib.sha256((root / "native-transport.ini").read_bytes()).hexdigest()


def test_native_transport_preserves_exact_source_and_input_roles(tmp_path) -> None:
    # Given a hash-bound stdlib transport carrying a concrete input member.
    expected = write_transport(tmp_path, ("input", "source.md", "4", "a" * 64))
    # When the separate-runtime boundary parses it.
    plan = read_transport(tmp_path, expected)
    # Then source-role and numerical metadata survive without loose JSON coercion.
    assert plan.inputs == (Member("source.md", 4, "a" * 64),)
    assert plan.source_order == ("00_frontmatter.md", "10_article.md")
    assert plan.sdk_commit == "45171a099a6a658c52ab689501de646a28485653"


@pytest.mark.parametrize("failure", ("pin", "wire", "stage", "row", "variables"))
def test_native_transport_refuses_changed_or_malformed_closure(tmp_path, failure) -> None:
    # Given actual transport files and their original independent hash.
    row = ("input", "source.md", "4", "a" * 64)
    if failure == "row":
        row = ("input", "source.md")
    expected = write_transport(tmp_path, row)
    if failure == "pin":
        expected = "0" * 64
    elif failure == "wire":
        (tmp_path / "native-wire.csv").write_text("mutated")
    elif failure == "stage":
        (tmp_path / "native-stage.json").write_text("mutated")
    elif failure == "variables":
        (tmp_path / "manuscript_variables.csv").write_text("malformed\n")
    # When the native boundary admits the changed closure.
    with pytest.raises(PublicationError):
        _ = read_transport(tmp_path, expected)
    # Then the caller-held pin and explicit structure are enforced.


def test_native_cli_refusal_preserves_typed_error_through_click(tmp_path) -> None:
    # Given an actual source file and a deliberately wrong caller-held pin.
    import subprocess
    import sys

    request = tmp_path / "request.json"
    request.write_text("{}")
    output = tmp_path / "analysis_output/rejected"
    command = [
        sys.executable,
        str(STAGE / "tools/render_manuscript.py"),
        "--request",
        str(request),
        "--request-sha256",
        "0" * 64,
        "--template-root",
        str(tmp_path),
        "--template-python",
        sys.executable,
        "--output",
        str(output),
    ]
    # When the real CLI rejects the source before reserving output.
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    # Then Click can propagate the typed refusal without masking it with a traceback mutation error.
    assert result.returncode != 0
    assert "source_pin" in result.stderr
    assert "TypeError:" not in result.stderr
    assert not output.exists()


@pytest.mark.parametrize(
    ("field", "replacement"),
    (
        ("sdk_commit", "0" * 40),
        ("template_commit", "0" * 40),
        ("source_order", "../outside.md"),
        ("schema_version", "broken"),
        ("source_date_epoch", "0"),
    ),
)
def test_native_transport_refuses_declared_pin_and_order_changes(
    tmp_path, field, replacement
) -> None:
    # Given a structurally valid transport whose declared selection was changed.
    _ = write_transport(tmp_path, ("input", "source.md", "4", "a" * 64))
    path = tmp_path / "native-transport.ini"
    config = configparser.ConfigParser(interpolation=None)
    config.read_string(path.read_text())
    config["native"][field] = replacement
    with path.open("w") as stream:
        config.write(stream)
    expected = hashlib.sha256(path.read_bytes()).hexdigest()
    # When even the changed transport's own correct hash is supplied.
    with pytest.raises(PublicationError):
        _ = read_transport(tmp_path, expected)
    # Then the framework/SDK selection and source order remain a closed contract.
