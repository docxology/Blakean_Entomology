# Interval report and reader API

Use this guide to interpret the structured outputs from the literary
interval study and to stage the public reader edition. The
[interval-geometry guide](../research/interval-geometry.md) explains the
measures, units, and weighting policies.

| Interface | Contract |
| --- | --- |
| [`GeometryRequest`](../../src/blakean_entomology/geometry_models.py) | Schema 1 identifies the corpus, candidate run, decisions, reading windows, and vocabulary. Optional selections name up to three illustrative sources and up to two window pairs. Coordinates use original text codepoints. |
| [`GeometryReport`](../../src/blakean_entomology/geometry_models.py) | Schema 1 returns per-source and cohort records, the primary cohort, its channel records, and channel intersections. The model reconciles candidate totals, reviewed and unreviewed counts, window events, and aggregate cohort source counts. Window pairs must identify distinct windows from the same source. |
| [`source_geometry_csv(report)`](../../src/blakean_entomology/geometry_io.py) | Serializes one row per source in report order to UTF-8 CSV bytes. Count fields distinguish candidate records, occupied codepoints, repeated coverage and overlapping pairs. The documented-window field uses `unavailable` when its source value is absent. |
| [Published-reader stager](../../tools/stage_published_reader.py) | Takes the deposited rendering-input ZIP and its expected SHA-256. It prepares the archived article, front matter and figures for the [published reader](../manuscript/README.md#reader-build-from-the-deposited-rendering-inputs). |

For the source-only installation and checks, use the
[public reproduction profile](../public-reproduction.md#public-clone-an-explicit-source-only-profile).
The [native SDK contract](../native-sdk.md) records the separate producer
environment and input admission requirements.
