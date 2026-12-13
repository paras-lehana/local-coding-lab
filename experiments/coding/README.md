# Reviewed four-task coding workflow

Collect original coding questions, review the delivered source, then grade it
inside the existing Linux isolation boundary. Collection and grading are
separate operations. Neither command downloads a model or installs a runtime.

This screen selects `intervals`, `ttl_lru`, `js_pool`, and `js_merge` from the
frozen twelve-task suite. It is a diagnostic subset, not a twelve-task score,
complete model ranking or proof that a passing implementation is correct.

## Reproduce the six-file final-output parser control

Use the same llama.cpp checkout and common library build as the
[parser report](../../reports/2026-12-13-six-file-final-output-parser-controls.json).
Compile `file_probe_output_parser.cpp` as C++17 with that checkout's
`common`, `include` and `ggml/include` paths and its `llama-common` import
library. Run the binary with the matching CPU library directory on PATH.

```text
parse.exe archived-template.jinja adapted-renderer-request.json authored-completions.json
python scripts/grade_file_probe_final.py final-wire-receipt.json
```

The adapted request carries the archived messages, tools, `tool_choice`,
`parallel_tool_calls` and `chat_template_kwargs` including
`enable_thinking`. The completion file maps descriptive labels to authored
strings in the corresponding template's output format. Feed the text after
the generation prompt, including an opening thought marker only when the
prompt has not already emitted it. The probe compares one-byte, seven-byte
and contiguous inputs. It loads the common library and does not load
weights or execute tool calls. The grade command takes the displayed text
and delivery evidence from an independently verified terminal wire receipt.

## Collect on the qualified Windows setup

The owned collector currently supports the exact catalog-pinned Dhir2B and
Dhir5B Q4/Q8 artifacts with their publisher runtime and separately admitted
profiles bounded by native16K. The exact Qwen3.5-9B Q4/Q5 contracts additionally
permit reviewed4K/16K profiles with the pinned b11838 runtime; native262K is not
collector qualification. QwenQ4's first coding attempt is admission-rejected,
and Q5 remains unverified/unrun. Dhir5B CPU4K has been collected; an accepted
identity does not mean every quant/context/placement has been tested. Its path and process guards currently target
the Windows installation under `E:/llm`; other models and hosts need their own
controller qualification. Start from the repository root:

```powershell
python scripts/run_coding_candidate.py `
  --profile dhir-2b-q4-cpu-4096-telemetry `
  --runtime E:\llm\runtimes\dhir-4e70a3aa-cpu `
  --model-path E:\llm\models\Dhir-2B-Q4_K_M.gguf `
  --authorization E:\llm\local-data\reviewed-recovery.json `
  --output E:\llm\local-coding-lab\local-data\coding-screen-new
```

Replace the authorization path with a current reviewed recovery document that
explicitly includes the selected profile. Do not change profile bytes after
review. When an authorization supplies a
`profile_sha256` map, every authorized profile must have a valid lowercase hash
and the selected file must match before preparation. Legacy name/date-only
documents remain accepted; newly prepared controls use exact hashes. Do not copy
an old event baseline
or renew its timestamp to bypass an unresolved interruption. The collector
requires a fresh output directory, current resource admission, no other loaded
engine, exact model/runtime pins, and a verified owned listener. It stops its
own engine afterward; it does not stop other applications.

Defaults are T0, seed73,2048 output tokens and1200seconds per whole request,
with a separate64-token/600-second plain greeting. Actual rendered input plus
output reserve must fit the effective single slot. A longer request requires
explicit `--extended-diagnostic` and its separate recorded cohort. No rubric,
grader source or expected answer is sent to the model.

## Freeze the source review

Wait for the final normal-stop receipt. Inspect `owned-coding.json`,
`coding/collect.json`, each saved request, and every response's complete visible
answer. Check exact question, alias, sampling, timing, calibrated input usage,
finish reason and source identity. A truncated or failed request stays unscored.

Copy [review-manifest.example.json](review-manifest.example.json) to a fresh
ignored review file. Its zero hashes and false approvals deliberately cannot
authorize execution. The [schema](review-manifest.schema.json) documents the
review contract; the adapter independently enforces the execution-critical
checks without adding a JSON Schema dependency.

Record these values after review, without changing the collected evidence:

- `controller_sha256`: SHA256 of the final `owned-coding.json` receipt, **not**
  the controller's Python source.
- `collector_sha256`: SHA256 of `coding/collect.json`, also sealed by the parent.
- `runtime_pins.node_sha256`: hash of the exact existing Linux Node executable.
- For each approved task: original request and response hashes, the explicit
  source selection, and SHA256 of the selected source encoded as UTF-8.
- `selection.kind` is `whole-answer` for a raw-source reply, or `fence` with a
  zero-based index among matching Python/JavaScript fences. Use the adapter's
  `selected_source` behavior: trim surrounding whitespace only. Whole answers
  containing fences are rejected. Select the proposed implementation by its
  meaning, never by which version passes the tests.

Keep approval false or omit a task until its review is complete. Never select
reasoning-only drafts, repair source, or replace the original answer. The
adapter creates a separately recorded extraction for isolated execution.

## Grade after collection, in Linux/WSL only

An existing Linux/WSL installation must provide `bubblewrap`, Python3 and an
already verified Linux Node binary. No installation or Windows-host fallback
is included. Run sequentially, with no model inference or builds alongside it.
From the repository root inside Linux/WSL:

```sh
python3 experiments/coding/grade_reviewed.py \
  --run /mnt/e/llm/local-coding-lab/local-data/coding-screen-new \
  --review /mnt/e/llm/local-coding-lab/local-data/coding-screen-review.json \
  --output /mnt/e/llm/local-coding-lab/local-data/coding-screen-new/grading-reviewed-new \
  --python-evaluator benchmarks/checks/coding-v1/evaluate.py \
  --js-evaluator benchmarks/checks/coding-v1/evaluate_js.cjs \
  --node /mnt/e/llm/tools/grading/node \
  --node-sha256 REPLACE_WITH_REVIEWED_LINUX_NODE_SHA256
```

Replace paths and the Node hash with the reviewed local identities. The output
must be a new subdirectory of the chosen run. The adapter verifies frozen
checker hashes, current run/review seals and each approved answer hash. Before
each execution it verifies isolated namespaces, absent host home/mount paths,
cleared environment and the exact read-only input inventory. This is the
existing boundary for reviewed simple code, not protection against hostile
native code or kernel exploits; see [grading policy](../../docs/grading.md).

Python retains768MiB virtual address,20second CPU and40second wall limits.
JavaScript retains8GiB virtual address,384MiB V8 heap,60second CPU and90second
wall limits. Virtual-address ceilings are not physical-memory allocations.
No candidate executes in the ordinary Windows or WSL host namespace.

Expected frozen check counts are intervals105, TTL/LRU34, async pool11 and
merge8. A compile/load failure may execute only one check; do not expand it
into105 independent failures. Time limits, transport problems, screening and
isolation failures remain unscored/review-required. Earlier completed results
and later pending rows survive a process-start exception in the final receipt.

`reviewed-grades.json` is raw local evidence. Review and sanitize an explicit
public export separately; keep original source, authorization and raw paths
outside Git. Completion, formatting, syntax/behavior and source grounding are
distinct. The adapter emits no twelve-task total or cross-model composite.

The Dhir5 CPU4K screen demonstrates why these statuses stay separate: intervals,
TTL and merge have completed behavioral failures, while the async-pool answer
is held by lexical screening for a local `process()` identifier. Screening is
not a finding of malicious intent and is not eleven failed behavior assertions.
The subsequent isolated compile-only check finds a SyntaxError (`await` in a
non-async function) without evaluating the unchanged candidate. It remains a
separate post-review diagnostic and cannot fill the missing pool behavior grade
or create a complete four-task accuracy score. See the
[Dhir5 record](../../docs/tasks/2026-12-03-dhir5/2026-12-03-dhir5-v0.13.0.md) and
[reviewed coding receipt](../../reports/2026-12-03-dhir5-q4-common-coding.json).

## Frozen implementation and offline checks

The public adapter originally came from the approved campaign adapter. Its
preparation-time docstring is retained for provenance. Its current isolation
pin tracks the runner with optional Canvas limits and the same coding defaults.
The original frozen
Python/JavaScript evaluators likewise remain unchanged, including legacy
formatting. Hashes and provenance are listed in the
[fixture directory](../../benchmarks/checks/coding-v1/README.md).
The adapter SHA256 is
`c9b58e86affce4cae5d550c7717866c27c60b6a86085fc872ed96b15f6dab28e`.

```sh
python -m unittest discover -s tests -p test_common_coding_reviewed.py
```

These contract tests use synthetic receipts and mocked process execution.
They do not run candidate code, load a model, invoke WSL or replace live
namespace verification. The separate owned-controller tests cover collection.

For the separately reviewed **full twelve-task** workflow, see
[FULL12.md](FULL12.md). It requires the exact ordered twelve-task collection,
whole-final-source approvals and the verified TypeScript5.9.3 closure.
Every task must have a valid isolated grade for a full12 subtotal; partial
attempts remain null. The four-task workflow and historical scores remain
unchanged.

## Grade a grouped native Python or SQLite delivery

Use [the grouped adapter](grade_group_reviewed.py) for a native Job whose
`result.json` maps each case to its `collection.json` receipt. Stop the owned
inference queue before launching Linux or WSL grading. The adapter verifies the
closed Job receipt, unchanged Windows events, frozen wire questions, per-case
receipts and the exact original visible answer before running a candidate.

Create a review JSON with schema `frozen-group-python-sql-v1`, a
`group_result_sha256`, a `closure` containing `receipt_sha256` and
`event_history_sha256`, and a `cases` object keyed by every collected coding
case. Give a completed reviewed case its `selection`, `source_sha256` and
`response_sha256`. Select `{"kind":"whole-answer"}` or
`{"kind":"fence","index":0}` to match what the frozen evaluator extracts.
Use `null` for incomplete, unreviewed or other-language cases. Record raw
answer format independently when grading code inside a Markdown fence.

```sh
python3 -B experiments/coding/grade_group_reviewed.py \
  --group local-data/my-run/group \
  --review local-data/my-run/review.json \
  --review-sha256 "$review_sha256" \
  --output local-data/my-run/isolated-grade
```

The new output directory holds per-case namespace and check receipts plus
`grades.json`. The adapter uses the original Python and SQLite checks and
never emits a full-suite score for a subset. Use the full twelve-task workflow
for isolated TypeScript and JavaScript grading.
