# Experiment coverage ledger

`campaign.py` tracks which model/configuration/metric combinations were planned,
tried, reviewed and reported. It does not execute experiments, grade answers,
download weights, retire files or choose a production model. The existing
[model catalog](../catalog/models.json) owns artifact identities; the historical
scorecard remains the authority for its recorded scores. Ledger links to those
records are provenance, not an automatic score migration.

The tool uses Python's standard library. Run it from the repository root. All
write commands require a fresh output filename and refuse to overwrite an
existing file. Review the new version before adopting it as the next ledger.

The initial public dataset is [catalog/experiment-ledger.json](../catalog/experiment-ledger.json),
with a [readable matrix](experiment-matrix.md) and
[CSV export](../reports/2026-12-02-experiment-matrix.csv). Its frozen
[December2 historical snapshot](../reports/2026-12-02-legacy-scorecard.json)
accounts for all80maintained scorecard records. Imported evidence is not new
inference; original statuses, cohorts, incomplete counts and addenda remain.

The maintained JSON uses compact serialization and sparse default cells to stay
below the repository's1MiB public-file limit. Only cells exactly equal to
`{"status":"not-tried"}` may be omitted: `materialize` and all renderers restore
those defaults, so displayed coverage is unchanged. Preserve every explicit
reason, planned/running/blocked/N/A state, selected measurement and sealed attempt.
Keep Markdown/CSV as readable views. After a future update, write reviewed JSON
with `ensure_ascii=False` and `separators=(',', ':')`, check its UTF-8 byte length,
and validate it again. Do not discard pending work or evidence to shrink a growing
ledger. If this representation eventually exceeds the limit, design a versioned
split format before publishing; the current single-file schema does not implement
that split.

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
python campaign.py --ledger ledger-v1.json add-metric --definition new-metric.json --output ledger-v2.json
python campaign.py --ledger ledger-v2.json record-attempt --definition attempt.json --output ledger-v3.json --select --reason "Reviewed complete run; retained prior snapshots"
```

`new-metric.json` contains one metric definition. `attempt.json` contains the
snapshot fields above; omit its seal for the tool to calculate it. Before
recording, fill the row's effective settings from the run receipt in a fresh
reviewed ledger revision. Do not mark planned guesses as effective settings.
All commands validate input first. Duplicate JSON keys, unknown fields,
unregistered dimensions, invalid values, NaN/Infinity, unknown identities and
changed seals are errors with exit status 2. Successful commands exit 0.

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
```

It checks expanding columns, zero versus absence, N/A reasons, retired artifacts
with pending tests, exact configuration/cohort identity, score denominators,
partial composites, immutable snapshots, selection history, strict parsing,
fresh-output refusal and escaping in Markdown/CSV.
