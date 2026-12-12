# Reviewed full twelve-task coding workflow

This adapter grades all twelve original coding questions after collection and
whole-final-source review. It does not collect answers, start inference, install
tools, download artifacts or run candidate code on the ordinary host. Use the
qualified collector and preserve its actual profile, questions, requests,
responses, timing, input-token calibration and normal-stop receipt first.

The full12 adapter is separate from the existing four-task diagnostic. A full12
subtotal exists only when every exact task has an observed, valid isolated
grade. Missing, truncated, interrupted, unreviewed, screened or infrastructure
rows remain null. The weighted campaign score always remains null here; this
workflow does not measure instruction discovery, many-file grounding, long
context, image capabilities or live editor reliability.

## Frozen tasks and expected successful check counts

| Task | Route | Frozen checks on a complete pass |
|---|---|---:|
| intervals | Python |105|
| ttl_lru | Python |34|
| dag | Python |64|
| csv_stream | Python |120|
| schedule | Python |61|
| inventory_fix | Python |10|
| multi_file | Multiple files through frozen Python evaluator |15|
| sql_report | SQLite through frozen Python evaluator |20|
| sql_islands | SQLite through frozen Python evaluator |20|
| ts_validation | Strict TypeScript compilation and behavior |26|
| js_pool | JavaScript |11|
| js_merge | JavaScript |8|

A valid compile/load failure can produce fewer checks and one observed task
failure. It is not expanded into all missing assertions failing. A purported
all-pass result with too few checks is unscored. The original frozen evaluator
bytes and checks are unchanged.

## Review exact collected evidence before execution

Copy [full12-review-manifest.example.json](full12-review-manifest.example.json)
into a fresh ignored review file. It deliberately has false approvals, null
hashes and an empty TypeScript closure, so it cannot authorize grading.

The adapter requires the exact ordered twelve-task request list in the parent
receipt, matching frozen prompts and suite hashes, recorded controls and
calibrated input usage. The parent must have finished without a new monitored
hardware event, hardware error or cleanup error. Its actual single stop receipt
must be `requested_stop` and the launcher must have exited normally. A resource
guard stop is not interchangeable with that normal stop. The caller must also
verify that all inference engines are currently off; a historical selected-run
receipt is not a global engine lease.

Set `controller_sha256` to the final `owned-coding.json` file hash and
`collector_sha256` to `coding/collect.json`, not controller source code. Copy the
exact profile SHA and these recorded parent fields into `recorded_controls`:
profile_name, cohort, max_tokens, deadline_seconds_per_case, request_sampling,
effective_context_tokens and native_context_tokens. The source verifies actual
profile bytes against both parent and review. It preserves the collector's
loopback8081 request contract; changing an endpoint or prompt requires a
separately reviewed collection cohort, not an edit to old evidence.

For each completed answer, read its whole visible final source, distinguish the
proposed replacement from quoted original code, and record an explicit source
selection plus original request/response and selected-source SHA256 hashes.
Never choose a fence because it passes the tests, repair an answer, substitute
a reasoning draft or approve an unfinished response. `whole-answer` accepts
unfenced code only. `fence` uses a zero-based index among the supported Python,
SQL, JSON, TypeScript and JavaScript code fences. Extraction trims surrounding
whitespace only. Keep each per-task approval false until that review is done.

All twelve requested tasks are required for this adapter; incomplete collected
prefixes are represented by pending null rows, never a shorter denominator.
The full12 score is assigned only after all twelve task rows are valid grades.

## TypeScript and runtime admission

Supply an existing verified Linux Node executable with SHA256
`67ca5783febb8bf85736c79fcdd92c8d6d465a0eb2a082672bcdfa76a506751c`.
There is no fallback to a different Node, installation or Windows execution.

Put the complete list from [typescript-5.9.3-files.json](typescript-5.9.3-files.json)
into `runtime_pins.typescript_files_sha256` and the Node pin into
`runtime_pins.node_sha256`. Review the compiler tree locally first. The selected
directory must contain exactly that125-file,23568832-byte TypeScript5.9.3 `lib`
closure, with no extra or changed files, symlinks or special objects. Do not
mount the surrounding tools directory. This list is the entire reviewed `lib`
tree, not a claim that all files are reachable by every compile.

The manifest file's byte hash is
`a150ef7268b54a6573beceedb3ad65d52c3d8e375e3202ee56eda51ecc7ccc78`.
The grader's canonical JSON fingerprint of the same list is
`f5eb91b10013e4f96b6a9d740d366f3ddf0820a96045babb81083a52875b357b`.
These are different defined encodings. Each compile lane additionally requires
the actual isolated command to return exactly `Version 5.9.3`; a manifest label
alone cannot satisfy version qualification. Keep this compiler version separate
from historical cohorts that used another compiler.

Root-reviewed [positive and strict-negative controls](../../reports/2026-12-03-full12-typescript-controls.json)
passed26/26 and25/26 respectively. The negative keeps runtime behavior unchanged
and fails only strict compilation withTS7006. These are maintainer-authored
infrastructure controls, with `model_score: null`, and must never be copied into
a model's accuracy. Their report SHA256 is
`38045d24e335c66bcfb51f0c9873f4a6af57b101c110129fbe5f7231089c275e`.

## Run sequentially inside existing Linux/WSL

Review all source and stop inference before running. The existing environment
must already provide Python3, bubblewrap and the pinned Linux Node/compiler.
From the repository root, using paths appropriate to your existing Linux mount:

```sh
python3 experiments/coding/grade_full12_reviewed.py \
  --run "$RUN" \
  --review "$REVIEW" \
  --review-sha256 "$REVIEW_SHA256" \
  --output "$RUN/grading-full12-new" \
  --python-evaluator benchmarks/checks/coding-v1/evaluate.py \
  --js-evaluator benchmarks/checks/coding-v1/evaluate_js.cjs \
  --node "$REVIEWED_NODE" \
  --typescript "$REVIEWED_TYPESCRIPT_LIB"
```

The variables represent reviewed local paths and exact review-manifest SHA;
they are not filled by the example. Use a fresh output subdirectory of the
selected run. The adapter checks pinned helpers/evaluators/isolation source,
then runs each approved source sequentially inside the existing namespace.
There is no host-execution fallback and no automatic retry or limit relaxation.

The preflight checks a separate network namespace, absent host home/mount
directories, cleared environment, exact selected input inventory and read-only
bindings. Only selected evaluators/source and explicitly admitted runtime and
compiler are exposed. TypeScript alone receives `TSC=/typescript/tsc.js`, with
its selected response bound read-only inside private `/tmp/answer`; emitted
files remain in private writable temporary storage. No output is written beside
the original answer. See [grading policy](../../docs/grading.md).

Python limits remain768MiB virtual address,20CPU seconds and40wall seconds.
JavaScript/TypeScript limits remain8GiB virtual address,384MiB V8 heap,60CPU
seconds and90wall seconds, with existing bounded output. Virtual address limits
are not physical-memory allocations. Isolation is for reviewed simple answers,
not protection against hostile native code or kernel exploits.

Timeouts, abnormal process exits, malformed grade delivery, capability screening
and isolation/compiler preflight failures remain separate null classifications.
A TypeScript failure needs a concrete `error TSnnnn:` diagnostic to count as an
observed compile failure. Empty, launch/resource or unknown compiler errors stay
unscored. Preserve failures and unchanged-input retries separately; do not
bypass capability screening globally.

`reviewed-full12-grades.json` is raw ignored evidence, including source hashes,
per-task outcomes and limits. Inspect it before a separately sanitized public
export. Process success means an attempt finished, not that every task was
graded or passed: always inspect `overall_twelve_task_score` and row statuses.

## Provenance and pure contract tests

The initial public adapter derived from the root-reviewed private v2 source SHA256
`f49ad5ef6c51de3325556e81c8293039b1c145eb351d6d11c91a2622848661c9`.
Its only source change is the repository locator from `parents[3]` to
`parents[2]`; all grading, isolation, version and classification behavior stays
identical at import. The original preparation docstring is retained for
provenance. The current adapter accepts equal numeric temperatures across the
launcher and collector, which can serialize the default as `0` and `0.0`.
Review manifests and on-wire requests still bind their original bytes and types.
The four-task I/O helper is pinned at
`c9b58e86affce4cae5d550c7717866c27c60b6a86085fc872ed96b15f6dab28e`.
Both adapters pin the current isolation runner, whose optional Canvas limits
preserve the coding graders' existing defaults.

```sh
python3 -m unittest discover -s tests -p test_full12_coding_reviewed.py
```

These pure contract tests use synthetic receipts, temporary files and mocks.
They do not launch a model, namespace, Node, compiler or generated answer.
Their only adaptation is the public source locator. Passing contract tests do
not replace actual namespace/compiler controls or source review.
