# Published manuscript and new native production

The published 1.0.0 article uses the actual pinned
[docxology/template](https://github.com/docxology/template) framework. Blake owns
corpus custody and reusable methods. Entomology owns source selection, animal
judgments, literary interpretation, graphical abstracts and publication inputs.

The [published PDF](../../Blakean_Entomology.pdf), registered DOI and release
assets are bound by [publication.json](../../publication.json). The deposited
rendering-input archive preserves the original native metadata, including its
then-unpublished status. Those source words describe the captured production
epoch; current public visibility is recorded separately. Do not edit frozen
article/configuration bytes to update a historical label.

## Reader build from the deposited rendering inputs

Use the [public rendering-input archive at Zenodo](https://zenodo.org/records/23900583)
to build the complete approved article with [Template at
`87704feae0a4490ef7dad9c931d268e8c30273c2`](https://github.com/docxology/template/tree/87704feae0a4490ef7dad9c931d268e8c30273c2).
The archive carries the prepared text, original bibliography and attributed
publication graphics. Its license notices and its intended distribution scope
are recorded in the archive and [publication record](../../publication.json).

Set `TEMPLATE_ROOT` to a clean Template checkout at that commit with its locked
Python 3.14 environment, Pandoc, pandoc-crossref and XeLaTeX. Set `ZIP` to the
absolute path of the local public archive
`Blakean_Entomology-1.0.0-rendering-inputs.zip`. From this repository root,
use Python 3.11 or later for staging and create a fresh detached checkout
where Template discovers working projects:

~~~sh
project="$TEMPLATE_ROOT/projects/working/Blakean_Entomology"
git worktree add --detach "$project" HEAD
python3 "$project/tools/stage_published_reader.py" --archive "$ZIP" \
  --archive-sha256 4ac022cc6503dbac50c4aed21717a92e51e668287db9a3d567333d37ef420e76
cd "$TEMPLATE_ROOT"
uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/Blakean_Entomology
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/Blakean_Entomology
~~~

Staging verifies the archive digest and size against the committed release
record and verifies every member. It copies the prepared manuscript,
bibliography, preamble and used figures, resolves the three display values in
the generated configuration and records the retained text's numeric values
for render parity. The build writes PDF and HTML under the worktree's
`output/` directory. Use the 42-page DOI PDF and the original native receipts
when citing the released pagination or original production. Fresh analytical
preparation and the original native edition have the separate prerequisites
below.

## Source and runtime contract

The default application pin is the actually qualified Python 3.11.17. The
peer Python 3.15 default was preserved in history and tested in a separate SSD
environment: its locked `pydantic-core==2.33.2` has no usable binary on this
platform. No full source build or 3.15 qualification is inferred. The
[runtime record](../../research/runtime-profile-20261102.json) scopes that
follow-up; the template writer keeps its separate pinned Python 3.14 profile.

Use the locked external CPython 3.11.17 application environment and a separately
selected compatible external template environment. Verify both Python prefixes
in the selected workspace. The recorded template source is exactly
`efce6d6f5b3c4e8e2bbf92d8250855a0a9389ae8`; the current qualified
writer environment is Python 3.14 with its own locked rendering dependencies.

Current Entomology 1.0.0 selects Blake 0.7.0 at
`263d7c83abe6f1309a64af3285a683c1b7672269`. New production uses native
schema 3. Historical schemas 1 and 2 remain readable with their exact original
pins and are refused for new host production. The
[host SDK contract](../native-sdk.md) is the authoritative profile table.
The host checks actual normal installed Git/RECORD/import-origin provenance
before producer access/output and closes that receipt through the request,
stage and separate-runtime transport.

The retained 0.4.0 paper and earlier analytical exports keep their actual
producers. A new source preparation, mathematical run, native writer result,
complete page/browser review and delivery are different evidence objects.
Federalism remains an independent sibling, with no runtime dependency here.

Use the supported public-repository/common-store lease. Keep TMPDIR, outer TMPPREFIX,
uv/Python caches, Matplotlib and TeX paths external. Never overwrite a prepared
or native epoch. Failed epochs retain raw errors and partial files.

## Prepare and admit the current native profile

Run tools/prepare_research_manuscript.py with independently held atlas, reference,
base-figure, casebook and additional-assets pins, the current authored Markdown
and bibliography, and a fresh ignored analysis_output destination. Preparation
publishes hydrated Markdown, copied assets, references and preparation.json.
This is a source result, not a native render. Native admission requires its
authored-source and bibliography hashes to remain current.

Create NativeRequest JSON using src/blakean_entomology/publication_contract.py.
Every input has an explicit path and caller-held SHA256: preparation receipt,
atlas, composition export, casebook, complete museum recto, object provenance,
config, preamble and `web_css`. The stylesheet is a required pinned input.
Retained composition/proximity exports keep their original producer receipts.
The new geometry run has its own analytical receipt; consuming it in a paper
is not a second numerical replay.

~~~sh
uv run --locked --no-sync python tools/render_manuscript.py \
  --request "$REQUEST" --request-sha256 "$REQUEST_SHA256" \
  --template-root "$TEMPLATE_ROOT" --template-python "$TEMPLATE_PYTHON" \
  --output analysis_output/new-native-epoch
~~~

The prepare-only option closes a fresh source stage without native acceptance.
Wrong request/input/template pins, changed members and occupied destinations
are refusing cases.

## Geometry assets and published edition

The [geometry contract](../research/interval-geometry.md) defines the new
source-support and review-exposure figures. Run
`python -m tools.extend_geometry_assets` with explicit parent, geometry
request/report/receipt and atlas pins to create an unused additional-assets
epoch. The builder verifies exact file membership, source joins, masters and
derived captions, preserves retained parent bytes, and refuses collisions.
Preparation rechecks these bindings before writing its own completion marker.

The current preparation is `analysis_output/doi-review-article-1.0.0-20261103-01`.
Its native schema-3 stage is recorded with exact hashes in
[the current qualification](../../research/review-candidate-1.0.0.json).
The new 42-page edition has the DOI on the authentic cover and richer
quotation-led graphical abstracts on physical pages 2–4. Geometry is
`letterpaper,margin=11mm,footskip=4mm`; body type remains 10 pt. The original
17 mm edition and the clipped-footer native01 remain retained. The real physical
bounds check rejects that failed output and accepts the corrected edition.
The current article corrects only its edition signposts in the body; analytical
producers, source records, review decisions and reading ceilings remain unchanged.
[Project status](../PROJECT_STATUS.md) distinguishes output review, canonical
consumer checks and actual delivery.

A noneditable qualification must explicitly rebuild the local package with
`uv sync --locked --no-editable --reinstall-package blakean-entomology`
and compare every installed member with its selected source. An unchanged
version label or a new environment does not prove that a local cached wheel
contains the current edits.

The stage's fixed `SOURCE_DATE_EPOCH` is a reproducibility timestamp, not
the actual execution date. The original command/native receipts retain run
time and process completion separately.

## Actual framework execution

The ordinary installed application produces the authentic-image cover and
three source-derived graphical abstracts. A thin worker in the separately
selected template runtime reads a hash-bound CSV/INI transport of the admitted
plan. It uses real framework manuscript hydration, prevalidate_for_render, the
shipped formalism.lua, pandoc-crossref and `PDFRenderer.render_combined`.
`EntomologyWebRenderer` inherits the actual `WebRenderer.render_combined`; its
only extension is the pinned CSS embedding step, which calls the native base
step and framework `embed_css` with admitted `web.css`. The PDF writer owns
Pandoc, BibTeX and TeX. HTML retains native citeproc, image/registry processing,
MathJax and base styling; keep its complete web directory and assets.

The framework hydrates Markdown and copies YAML. The adapter applies the real
framework substitution and confined atomic writer to the resolved YAML, then
runs native configuration/token validation. The admitted tokenized configuration
stays unchanged. Checking only the missing-key list does not prove that the
resolved configuration contains its values.

Project CSS gives each wide table one horizontal scroll container. Native table
layout, caption wrapping to the container width and a caption fixed at its left
edge retain readable captions while the data scroll. Verify actual horizontal
wheel behavior and settled frames at mobile and desktop widths; a desktop table
that fits should remain unscrolled.

A physical PDF height attribute must not distort an image when the HTML width
shrinks. The current project CSS preserves natural proportions; verify every
loaded image at actual desktop and mobile widths, including material witnesses
and both geometry figures. File dimensions alone do not qualify browser layout.

Source configuration and preamble delay the native TOC until after the three
abstracts. Verify physical cover1, abstracts2–4 and TOC5 in the actual PDF.
Printed counters alone do not establish physical page order.

## Native syntax

Use stable sec:, fig:, tbl: and eq: labels and Pandoc bracket references.
Let native counters number body sections, figures, tables and equations. Write
formalism Divs and references as follows:

~~~markdown
::: {.definition #def:example title="A precise title"}
A source-grounded definition.
:::

The preceding contract is [@def:example].
~~~

Use proposition / prop: for justified propositions. Displayed equations use
dollar-delimited math followed by an eq: ID. Cardinality and absolute values
use \lvert...\rvert. Put a caption immediately beneath each table:
: Caption {#tbl:example}. Keep appendix headings explicitly unnumbered with
stable section labels. Do not create a second project numbering engine.

Numbered targets use native ordinal references. Deliberately unnumbered
appendices use descriptive Markdown anchor links, for example
`[Appendix A](#sec:appendix_a)`; do not request their ordinal with
`[@sec:appendix_a]`. The same distinction applies to other unnumbered headings.

One final unnumbered References heading and empty refs Div give both editions
a bibliography location. The actual PDF injector suppresses natbib's duplicate
heading. Duplicate/undeclared labels and undefined references must fail the
real filter preflight even when an underlying native filter only warns.

## Qualification and closure

native-stage.json binds admitted inputs and project production code. The
transport closes those bytes for the selected runtime. native-render-receipt.json
is written only after both actual writers succeed, actual `pdfinfo` reports the
admitted resolved title and a positive physical page count, PDF text and HTML
contain no unresolved declared-token syntax, and every original stage, project
and template source member revalidates. Raw reader outputs are retained. A
valid PDF with a literal title token must fail specifically at the title check.
The receipt records imported template modules, runtime prefixes, resolved
manuscripts, output checks and artifact hashes.

Run full normally installed tests, strict package and changed-tool checks,
lint and separate application 90% / infrastructure 60% branch-aware coverage.
Exercise actual native CLI success/refusal and native semantic controls.
Inspect new source figures and every final physical page; obtain independent
acceptance bound to the exact final receipt/PDF. These are distinct from
specialist scientific review, complete image-corpus review or public release.

## Retained qualification history

The [preceding guide](../../research/history/documentation-maintenance-20261103-preimage/docs/manuscript/README.md)
preserves the complete former instructions and their exact source bytes.
The [0.4.0 native record](../../research/template-native-20261030.json),
[planning qualification](../../research/review-planning-20261030.json) and
[schema-2 admission](../../research/native-sdk-admission-20261031.json) remain
evidence for their named epochs. Their counters, source overlays, standalone
print paths and one-shot grants do not qualify current production.

Use the current profile above and the [SDK contract](../native-sdk.md) for a
new epoch. [Maintenance](../maintenance.md) describes source/release identities
and the separate documentation closure.
