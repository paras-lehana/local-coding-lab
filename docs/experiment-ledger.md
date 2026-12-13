# Experiment coverage ledger

**13 December ? pin the CSV results to specific configurations.**
Recovered two historical Qwen3-1.7B thinking-on rows and attached
the exact partition evidence to 13 existing rows. Qwen2.5-Coder 14B's
previously unselected CSV behavior cells now show its verified
**44/120** isolated result. The archive preserves all 1,750 old
attempt seals and 441,939 other explicit cells.
[Current CSV matrix](../reports/2026-12-13-experiment-tables-csv-archive-v1/index.md)

**13 December ? field-level evidence in the current matrix.** All nine
facts have typed match columns. Each supporting citation has a separate
column for grounded credit. This preserves cases such as Qwen3.5-9B's
correct deletion decision with the wrong citation and Bonsai's wrong
path value despite citing the right document. Each row remains on its
original runtime and route configuration.
[Current field matrix](../reports/2026-12-13-experiment-tables-file-fields-v1/index.md)

**13 December · distinguish screenshot delivery from model accuracy.** The
comparison tables record the frozen PNG's presence on the wire, successful
image token and batch counts, and exact omission output. The 1,806
unreviewed configurations show `not-tried` in these columns.
[Current matrix](../reports/2026-12-13-experiment-tables-screenshot-delivery-v1/index.md)

**13 December · searchable file-route evidence.** The preceding 366-column
export shows how many source paths the original request named, whether first read
order followed the exact returned prerequisites, and how many source
returns reached acknowledged and finished requests. These measures can
be populated from a closed tool archive independently of final-answer
quality. [Current matrix](../reports/2026-12-13-experiment-tables-file-route-audit-v1/index.md)

The [9 December tables](../reports/2026-12-09-experiment-tables-research-and-editor-v1/index.md) contain 1,351 rows and 304 columns. Offline token measurements and live model requests have separate entries. The [current plan](tasks/2026-12-05-qwen4-35b-plan/2026-12-09-research-and-resume.md) identifies which missing checks affect deployment.

`campaign.py` tracks which model/configuration/metric combinations were planned,
tried, reviewed and reported. It does not execute experiments, grade answers,
download weights, retire files or choose a production model. The existing
[model catalog](../catalog/models.json) owns artifact identities; the historical
scorecard remains the authority for its recorded scores. Ledger links to those
records are provenance, not an automatic score migration.

The tool uses Python's standard library. Run it from the repository root. All
write commands require a fresh output filename and refuse to overwrite an
existing file. Review the new version before adopting it as the next ledger.

The maintained public dataset is [catalog/experiment-ledger.json](../catalog/experiment-ledger.json),
with a [current matrix index](experiment-matrix.md) and complete paired
[Markdown/CSV pages](../reports/2026-12-07-experiment-tables-gemma3-12b-v1/index.md). Its frozen
[December2 historical snapshot](../reports/2026-12-02-legacy-scorecard.json)
accounts for all80maintained scorecard records. Imported evidence is not new
inference; original statuses, cohorts, incomplete counts and addenda remain.

The current [3 December Qwen9-inclusive paginated tables](../reports/2026-12-03-experiment-tables-qwen9/index.md)
provide smaller downloads of the maintained coverage dataset: 92 candidate groups,
271 configurations, 159 sealed attempts, 105 metrics and 32 setting dimensions.
Five paired Markdown/CSV pages contain 81, 62, 47, 47 and 34 rows, with all 179
columns repeated on each page. Each table file stays within the chosen 262144-byte limit. The
[current manifest](../reports/2026-12-03-experiment-tables-qwen9/manifest.json)
pins the source data digest, exact row identities and each file's bytes/SHA256.
The Qwen9 import preserves all155earlier sealed attempts and80historical references.
The preceding Dhir5 import preserved all116then-existing attempts. Rows separate Dhir5 greetings, Indic, actual file use, coding,
compile-only syntax, no-repack memory observations and inline context variants.
The 16K/f16 run has 12 graded variants; the matched q8 KV run has eight graded
variants, one deadline observation and three blocked, uninvoked variants with no
attempts. Its quality stays null for incomplete work. Qwen9 retains its original
planned row plus four observed rows: greetings, actual files, Indic and a pre-engine
coding admission rejection. No coding quality is inferred from that rejection.
New metric columns default to not-tried for old rows rather than invented scores.

The earlier [267-row Dhir5 checkpoint](../reports/2026-12-03-experiment-tables-dhir5/index.md)
remains intact. The earlier [221-row GPU checkpoint](../reports/2026-12-03-experiment-tables-gpu/index.md)
and its [manifest](../reports/2026-12-03-experiment-tables-gpu/manifest.json) remain
unchanged: 83, 63, 47 and 28 rows with 172 columns. The earlier
[204-row dated view](../reports/2026-12-03-experiment-tables/index.md)
and its [manifest](../reports/2026-12-03-experiment-tables/manifest.json) remain
unchanged:84,63and57rows with168columns. These dated views are not additional
attempts or rankings. The legacy-named [CSV export](../reports/2026-12-02-experiment-matrix.csv)
is preserved byte-for-byte at the 221-row GPU checkpoint, despite its older filename.
Use the current page CSVs for every row. The complete current flat Markdown would
be 1,135,420 bytes, above the repository's 1MiB file limit, so the canonical
Markdown path now contains an explicit complete-page index. No rows or columns
were discarded, and the historical CSV was not replaced with a different schema.
Every later paginated import uses a fresh directory and retains older views.

The maintained file is a **versioned storage index**. Its sibling
named parts directory (currently `experiment-ledger-qwen9-v1.parts/`) contains ordered metadata, candidate headers,
configurations, immutable attempts and selection history. Each reference pins a
relative filename, byte length and SHA256. A separate SHA256 pins the assembled
ledger. Every index and part stays below the repository's1MiB public-file limit;
the writer targets512KiB per part and never splits an individual record.

Use `campaign.load_ledger(path)` for either this index or an older monolithic
ledger. It returns the same in-memory schema version1 used by validation,
mutation, coverage and render functions. `campaign.read_json(path)` remains a
generic strict JSON reader and does not follow references. The CLI uses the
ledger loader automatically. Portable JSON rendering still produces a complete
monolithic ledger; it can exceed the publication limit and belongs in an ignored
temporary directory when large.

Sparse default cells remain supported. Only cells exactly equal to
`{"status":"not-tried"}` may be omitted: `materialize` and renderers restore them.
Preserve every explicit reason, planned/blocked/N/A state, selected measurement
and sealed attempt. Splitting does not alter data, infer scores, remove evidence
or materialize absent cells. The migration retained all95existing seals,
80historical references and194configuration/84metric semantics; its Markdown/CSV
views were required to remain byte-identical. Later imports can add rows normally.

The loader rejects missing or damaged parts, unsupported versions, absolute or
traversing paths, Windows path aliases and device names, duplicate/case-colliding
references, symlink/junction redirects beneath the resolved index directory,
orphan/duplicate identities and modified
attempt seals. It verifies each local part before assembling and validating the
complete dataset. These are consistency checks, not cryptographic signatures:
repository review still protects against someone rewriting data and its hashes.

Writes require a fresh index filename **and** a fresh sibling parts directory.
The writer prepares and validates all records, writes and flushes all parts, then
writes the index last. An I/O failure can leave unreferenced parts or an incomplete
new index for review; loading an incomplete index fails closed. Existing data
remains untouched. Ancestors of the chosen index directory may themselves be
redirects; containment is relative to that directory's resolved location. There
is no automatic cleanup or replacement of previous data. This is not a
multi-file transaction or a guarantee against concurrent filesystem changes.
Do not copy an index without all its referenced parts. To adopt a replacement,
first verify its full assembled data and rendered views, copy its fresh parts,
then replace the intended index as a separately reviewed repository change.

## What a row and a column mean

A candidate has an artifact lifecycle and nested configuration rows. A row has
one cohort, one benchmark identity, exact requested settings and observed
effective settings. Registry dimensions can include runtime commit, weight
quant, reasoning budget, seed, context, K/V types, cache location, GPU residency,
batch sizes and hardware profile. Register each setting before using it; do not
hide differing settings behind one row label.

Every registered metric is a column in every configuration. JSON, Markdown and
CSV exports fill absent cells with `not-tried`. Adding a column does not imply
that earlier models were evaluated on it. Markdown and CSV also show every
requested/effective dimension; absent effective values say `not-recorded`.

| Cell or value | Meaning |
| --- | --- |
| `not-tried` | No result has been selected for this metric. |
| `planned` / `running` | Intent or a live work state, not evidence of completion. |
| `blocked` with a reason | The test is unfinished for a stated reason. |
| `collected` / `reviewed` | A selected immutable snapshot contains the observation. |
| `graded` / `reported` | A selected snapshot supports the numeric grade/report stage. |
| `not-applicable` with a reason | An unsupported capability, such as native image generation for a text-only model. It is neither zero nor a pass. |
| `0` | An actual measured value, retained in exports with its evidence reference. |

Row status is a summary for the row; it never fills pending metric cells. A
reported row may still have `not-tried` columns added later. `retired` is an
artifact state, not a test status. Retiring a file requires a reason and hashed
evidence references, preserves every pending cell and does not authorize the
tool to delete anything.

## Minimal valid ledger

This example describes a planned run, not a measured model result. It deliberately
leaves effective settings empty until runtime observations exist.

```json
{
  "schema_version": 1,
  "registry_version": 1,
  "dimensions": [
    {"id": "runtime", "label": "Runtime", "type": "string", "required": true},
    {"id": "quant", "label": "Weight quant", "type": "string"},
    {"id": "context", "label": "Context tokens", "type": "integer"}
  ],
  "metrics": [
    {"id": "hi_seconds", "label": "Greeting latency", "kind": "number", "unit": "seconds"},
    {"id": "private_v1", "label": "Private instruction suite v1", "kind": "score", "denominator": 36}
  ],
  "candidates": [{
    "id": "example",
    "name": "Example candidate",
    "artifact": {"state": "not-downloaded", "catalog_id": "example-catalog-id"},
    "configurations": [{
      "id": "example-q4-32k-s73",
      "label": "Planned Q4 32K control",
      "status": "planned",
      "cohort": "extended",
      "benchmark_id": "instruction-suite-v1",
      "requested": {"runtime": "commit-to-be-pinned", "quant": "Q4_K_M", "context": 32768},
      "effective": {},
      "cells": {}
    }]
  }],
  "attempts": []
}
```

Use `schema_version: 1` and a positive `registry_version`. Supported dimension
types are `string`, `integer`, `number`, `boolean` and `string-list`; optional
`values` restricts permitted values. `required: true` means the dimension must
appear in requested settings, and in effective settings before any attempt is
recorded. Optional dimensions remain omitted when unknown. Do not substitute
zero, `false` or a guessed value for an unknown setting.

Metric kinds are `score`, `number`, `text` and `boolean`. A score always requires
a positive denominator. Put a fixed expected denominator in its registry
definition to reject mismatched suites. A changed rubric or denominator gets a
new metric ID. Adding a metric increments `registry_version`. Adding/changing
dimension definitions requires an explicit, reviewed ledger revision; there is
no automatic dimension migration. New optional dimensions can be absent in old
rows; new required dimensions need genuine historical evidence or a separate
ledger/schema migration, never invented backfill.

## Immutable evidence snapshots

An attempt is a snapshot, not a mutable job state. It includes:

- Unique `id`, original `run_id`, `configuration_id` and stage `status`.
- The row's exact `cohort`, `benchmark_id`, `requested` and `effective` values.
- An `outcome` distinguishing completion, partial/output-limited answers,
  deadlines, transport/hardware/resource stops, capacity rejection, unsupported
  operations and harness errors.
- `metrics`, each with `value` and boolean `complete`; scores also have
  `denominator` and require `complete: true` plus a graded/reported snapshot.
- Nonempty `evidence`: objects with `path` and lowercase 64-character `sha256`.
- An `integrity_sha256` seal, added by `record-attempt` when absent.

Example measurement objects are
`{"value": 18.2, "complete": true}` for latency and
`{"value": 31, "denominator": 36, "complete": true}` for a fully graded
36-point suite. An unfinished 12-case coding suite has **no score out of 12**.
Record completion counts or case-level observations as separate metrics, keep
the suite score pending, and preserve the partial outcome.

Evidence references must point to actual collection, source-review and grading
receipts as appropriate. The ledger checks their shape and snapshot integrity;
it does **not** open or hash those external files, prove a benchmark ran, or
establish that a source-review record is sufficient. The operator must verify
those facts before recording a measured cell. Keep private sources and raw
answers in ignored local data; public ledgers contain safe references only.

The seal detects accidental changes to an existing snapshot. It is not a
signature against someone deliberately changing a snapshot and recomputing its
hash. Repository review and retained raw evidence provide the audit trail.
`record-attempt` refuses reused IDs, including an identical duplicate. Later
review/grade/report stages use new snapshot IDs, retaining the same `run_id`
when they describe the same run. A run ID cannot be reused for another config.
Changing a configuration that already owns snapshots invalidates their exact
identity; create a new configuration for different settings.

An explicit `--select --reason` chooses a new snapshot for the table and records
old/new selections in `selection_history`; previous snapshots remain. Without
`--select`, the snapshot is stored without changing displayed cells. Blocked
attempts are stored without `--select`; use an explicit blocked cell reason for
the corresponding unmeasured task. Selection does not promote a model.

## Commands

Replace the example filenames with your versioned ledger paths. No command
below launches an engine or executes generated code.

```powershell
python campaign.py --ledger ledger-v1.json validate
python campaign.py --ledger ledger-v1.json render --format markdown --output coverage-v1.md
python campaign.py --ledger ledger-v1.json render --format csv --output coverage-v1.csv
python campaign.py --ledger ledger-v1.json render --format json --output materialized-v1.json
python campaign.py --ledger ledger-v1.json coverage --output counts-v1.json
python campaign.py --ledger ledger-v1.json split --output ledger-v2.json
python campaign.py --ledger ledger-v1.json render-pages --output-dir tables-v1
python campaign.py --ledger ledger-v1.json add-metric --definition new-metric.json --output ledger-v2.json
python campaign.py --ledger ledger-v2.json record-attempt --definition attempt.json --output ledger-v3.json --select --reason "Reviewed complete run; retained prior snapshots"
python campaign.py --ledger ledger-v2.json add-metric --definition new-metric.json --output ledger-v3.json --split-output
```

`new-metric.json` contains one metric definition. `attempt.json` contains the
snapshot fields above; omit its seal for the tool to calculate it. Before
recording, fill the row's effective settings from the run receipt in a fresh
reviewed ledger revision. Do not mark planned guesses as effective settings.
All commands validate input first. Duplicate JSON keys, unknown fields,
unregistered dimensions, invalid values, NaN/Infinity, unknown identities and
changed seals are errors with exit status 2. Successful commands exit 0.

`split` converts either storage form into a fresh split index. Mutations retain
the older monolithic-output default; pass `--split-output` for a bounded split
result. `--part-bytes` selects a1024–1048575byte maximum (default524288).
An oversized single metadata object or record fails before publication instead
of truncating content. Version1 stores individual records whole; unusually large
records require a separately reviewed schema extension, never dropped evidence.

`render-pages` writes a fresh directory of paired Markdown and CSV pages, each
with every registered column. It splits only between complete configuration
rows and repeats headers. Its default page limit is524288bytes; `--part-bytes`
uses the same bounds as split storage. A single oversized row fails explicitly
before files are created. Existing full-table exports remain supported.

The readable `index.md` links every page. `manifest.json` records the exact source
ledger digest, configuration IDs, row/column counts and file hashes; it is written
last after all pages succeed. An I/O failure can leave an incomplete fresh folder,
which must not be treated as published output. The tool never overwrites it,
drops a column to fit, rewrites sealed attempts or promotes a model. This keeps
the growing experiment matrix within the public repository's file-size limit.

## Historical scorecard and comparisons

Use a configuration's optional `legacy_scorecard_refs` for explicit mappings:

```json
{
  "store": "path/to/historical-scorecard.json",
  "run_id": "existing-run-id",
  "evidence": [{"path": "path/to/source-receipt.json", "sha256": "actual-sha256-here"}]
}
```

The placeholder hash above must be replaced with the actual lowercase SHA256.
These references do not fill cells or copy scores. Historical records remain
unchanged. Cohorts are `frozen-1200`, `extended` or `diagnostic`; give different
cohorts separate rows even when weights/settings otherwise match. Separate
benchmarks, requested settings and effective settings cannot share results.

An optional top-level `composite` has explicit score metric `weights` summing
to one. The Python API `composite(data, configuration_id)` returns a descriptive
percentage only when every selected component is graded/reported, complete
and compatible with the row's identity. It does not renormalize missing
components, rank models or promote a winner. Composite suitability still needs
human/methodology review; a complete score alone does not establish safety,
capability parity or editor usability. Coverage counts describe work coverage,
not quality, and never treat N/A as a passed test.

## Verification

The focused offline suite uses synthetic evidence strings and temporary small
JSON files; it never reads weights or executes a model answer:

```powershell
python -m unittest discover -s tests -p test_campaign_ledger.py -v
python -m unittest discover -s tests -p test_campaign_storage.py -v
python -m unittest discover -s tests -p test_campaign_tables.py -v
```

It checks expanding columns, zero versus absence, N/A reasons, retired artifacts
with pending tests, exact configuration/cohort identity, score denominators,
partial composites, immutable snapshots, selection history, strict parsing,
fresh-output refusal and escaping in Markdown/CSV.

Storage tests cover exact roundtrip, unchanged exports/seals, old monolithic
inputs, missing/corrupt parts, duplicate/orphan identities, unsafe paths and
redirects, output collisions, bounded records and index-last write failure.
