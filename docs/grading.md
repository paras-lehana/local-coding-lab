# Verify code in isolation

3December2026: the new full12 TypeScript lane now has actual stopped-engine
[positive and strict-negative control evidence](../reports/2026-12-03-full12-typescript-controls.json).
Pinned Linux Node and the125-file TypeScript5.9.3closure pass namespace/version
checks. Positive code passes26/26; unchanged runtime behavior plus an unused
implicit-any parameter passes25/26 and fails only strict compilation withTS7006.
These are maintainer-authored harness controls, not model scores. Preserve the
different historical compiler version and existing resource limits in comparisons.

The collector never executes model output. Review an answer first, then place
its implementation in `candidate.py` and its proposed tests in `model_tests.py`
inside a new ignored local-data grading directory. Preserve the original code;
do not repair it before recording the initial result. Copy
`benchmarks/checks/router_v1.py` into that directory as `behavior_checks.py`.
Only those three regular files are exposed to the optional grading runner.

On Linux, or an existing WSL Ubuntu installation with `bubblewrap` and Python:

```bash
python3 scripts/run_isolated.py \
  --directory local-data/my-run/grading \
  --output local-data/my-run/grading-result.json
```

From Windows, use the corresponding Linux paths, for example:

```powershell
wsl -d Ubuntu --exec python3 /mnt/e/llm/local-coding-lab/scripts/run_isolated.py --directory /mnt/e/llm/local-coding-lab/local-data/my-run/grading --output /mnt/e/llm/local-coding-lab/local-data/my-run/grading-result.json
```

The runner does not install WSL or packages and has **no Windows-host fallback**.
It refuses an existing output. Its preflight checks namespace separation,
absence of host home/mount directories, the three-file input inventory and the
cleared environment. A failed preflight saves evidence and executes no test
file. The process namespace is isolated; the host network namespace is not
shared. Only the system runtime and selected source files are bound read-only.
The candidate cannot see the rest of your checkout, Windows drives or home.

The [two-phase synchronization fixture](../benchmarks/checks/sync-planner-v1/README.md)
uses a separate `scripts.run_sync_planner_isolated` entry point with the same
namespace and process limits. It mounts the two reviewed source modules and
the two test scripts. Score each phase from its own saved implementation.

Each process has a 20-second wall limit, 10-second CPU limit, 512 MiB address
space, capped descriptors/processes and 1 MiB per captured output file. Review
the saved return codes and unittest output; a generated test can fail while
the separately checked implementation passes. Do not call such a failure a
model syntax error. The runner returns nonzero on either failed grading pass.

Run grading invocations sequentially on the shared WSL host. On 17 October,
concurrent invocations passed their namespace probes but three later processes
failed with `bwrap: fork: Resource temporarily unavailable`. Preserve those
outputs as infrastructure failures, then retry unchanged inputs and limits in
new result files. Record the selected result and both hashes; never count a
process-creation failure as an incorrect model answer or relax isolation.

For the owned Continue merge exercise, `scripts/verify_editor_reread.py`
checks the read-only follow-up against the original request, the pinned changed
rule, and the actual request and response bodies. Pass `--wire`, `--first`,
`--last`, `--initial-request`, `--packet`, `--fresh-rule`, and `--output`.
The first and last indices are inclusive and cover only the changed-rule
question and its tool continuations. The verifier identifies the latest
backend response that issued a read for the rule. The final request must
carry exact returns for all rule reads from that response and end its rule
history with one of them. A conflict under one of those call IDs anywhere
in the captured window prevents a passing grade. The final reply must be
the exact two-field JSON answer. The receipt records any exact delivery,
latest-read evidence, and answer accuracy separately. Exit code 2 means
the verified receipt has an incomplete or incorrect result. The changed-rule
second-save grade is part of the separate Canvas exercise.
[Continuity controls](../reports/2026-12-16-qwen4-editor-reread-continuity.md)

A passing finite suite is not proof of a correct implementation. The frozen
private merge checks missed local-only keys and nested mutable values inside
shallow copies. Additional checks exposed both after source review. Preserve
the frozen scores and label these as post-review diagnostics, including when
they were prepared; do not retrospectively call them held out.

Inspect **all visible assistant turns** in `turns.json`, not just `answer.txt`.
The latter contains the final tool-free message. A model may provide an
implementation before another tool call and finish with the migration/tests.
Record the selected turn and code-fence index; do not grade such visible code
as missing. Reasoning-only drafts are not delivered implementations. In the
GLM Q5 held-out case, the TypeScript implementation appears in visible turn 4,
before a final schema read, while the last message contains SQL and examples.

Also distinguish quoted original code from the proposed replacement. The
27October Flint capped router answer quotes the buggy `merge_config` before
writing its fix. The legacy helper selects the first matching fence and would
therefore grade the original. Explicitly record the reviewed implementation's
turn/fence index and hash, extract it unchanged with its intended tests, then
use the same isolated checks. Do not repair either block or choose one because
it passes. Selection follows the answer's meaning and stated replacement.

This is a restricted environment for reviewed simple Python answers, not a
guarantee against actively hostile native code or a kernel exploit. Use a
disposable VM for that threat model. Do not mount credentials or run unknown
answers on the normal workstation to work around unavailable isolation.

The six contract groups correspond to the existing 12 behavior points. The
checks were added after the first answers were collected; they are not held out.
Score instruction discovery, grounding, absent facts, test quality and actual
reads separately using the rubric. Do not award behavior points for syntax alone.

## TypeScript and SQLite

`scripts/grade_ts_sql.py` additionally accepts reviewed `candidate.ts`,
`migration.sql`, the frozen `schema.sql`, and the two independent
`benchmarks/checks/ts_sql_v1.*` checks. Supply an already verified Linux Node
binary and TypeScript `lib` directory explicitly. There is no package installation
or Windows execution fallback in the grader. It compiles with strict TypeScript
settings and executes the emitted JavaScript only inside the namespace.

Node uses a 128 MiB JavaScript heap limit and an 8 GiB **virtual address** ceiling
for V8 reservations; this is not an 8 GiB physical-memory allocation. Compilation
plus JS checks have a 60-second wall limit and 30-second CPU limit. SQLite retains
the Python runner's 20-second / 512 MiB limits. Preserve initial errors before any
repair. A failed migration is not six independently observed assertion failures.

The SQLite checker strips leading comments from trace statements before checking
transaction boundaries. Its uniqueness/reference checks insert their own rows,
so loss of original data does not also masquerade as a missing constraint.
This correction was made during the 15 October campaign: original results are
retained, unchanged candidates were rerun, and the report identifies affected
scores. The positive control includes leading line/block comments.

## WASI event reconciliation

The Windows [event grader](../benchmarks/checks/event-reconciliation-v1/README.md#windows-wasi-grading)
embeds the exact reviewed Python source and the original twelve-group checker
in a standard-input packet for pinned WASI Python. Group verdicts, load errors
and writes to the console have distinct fields. The actual model reply still
requires the original terminal-delivery check and a source review. The
[isolated authored controls](../reports/2026-12-15-event-wasi-packet-controls.md) verify the loader, scoring
and guest isolation before a candidate run.

## WASI Python inventory diagnostic

One reviewed inventory response was graded in CPython 3.12.0 under
Wasmtime 50.0.4 on Windows. The guest received the runner, frozen suite,
and exact answer through standard input. It received no host directory
mounts, environment variables, network, or WASI threads. The filesystem
and networking controls failed as expected, and an infinite loop hit
the fuel limit. A 128 MiB guest-memory limit, host deadline, and sampled
host memory guard bounded execution. The runner reproduced the Linux
inventory totals for three archived inputs and the failure labels for
two of them. The Q4 response's four passes are a separate diagnostic
with a hash-bound source-screen allowance. Keep established Linux
results for the other tasks and runtimes.
[Runtime and unchanged-input controls](../reports/2026-12-13-qwen35-0p8b-q4-inventory-wasi-diagnostic.json)

The TTL/LRU cross-check exposed a Python-version difference. Under
CPython 3.12, a missing `Any` annotation stops one archived answer
before fixture calls. Python 3.14 defers ordinary annotations by
default. A separate 3.12 compilation control with postponed
annotations reproduced all 34 saved outcomes and error messages for
that exact answer. Record the interpreter and annotation behavior when
comparing results. Preserve resource-limit traps as grader outcomes.
[Exact cross-check](../reports/2026-12-13-wasi-archived-ttl-screen-diagnostics.json)
· [Python 3.14 annotation semantics](https://docs.python.org/3.14/whatsnew/3.14.html#pep-649-pep-749-deferred-evaluation-of-annotations)

## Worker-pool settlement diagnostics

Use the frozen JavaScript scorer for the existing eleven checks. The separate
settlement fixture adds three post-review cases with controlled promises.
Verify that an observed rejection reaches the caller while another worker is
still pending, that success waits for a replacement worker, and that a null
rejection stops scheduling and reaches the caller intact.

```powershell
node tests/js_pool_settlement_controls.cjs
```

That command runs only maintainer-authored controls. Keep reviewed model
source within the existing Linux namespace and process limits when applying
the fixture. Give the diagnostic its own result and retain the original
checker, score, deadline and closure record.
[Fixture](../benchmarks/checks/js-pool-settlement-v1.cjs)
· [Control outcomes and archived inputs](../reports/2026-12-13-worker-pool-settlement-cross-model-review.json)

Run a reviewed, unchanged `candidate.js` through the pinned Linux Node
runtime using the exact candidate and runtime digests. Use a fresh receipt
within ignored grading data.

```bash
python3 scripts/grade_worker_pool_settlement.py \
  --candidate /path/to/reviewed/candidate.js --candidate-sha256 "$CANDIDATE_SHA256" \
  --node /path/to/linux/node --node-sha256 "$NODE_SHA256" \
  --output local-data/worker-pool-settlement/grade.json
```

The runner verifies process, mount and network namespace separation and the
read-only input mounts before opening the candidate in Node. The receipt
distinguishes valid assertion failures from a timeout, failed preflight or
uninterpretable output. Exit zero indicates that the verdict was collected.
Read the individual `checks` and the separate unhandled-rejection field.
[Guarded registration and exact inputs](../reports/2026-12-13-worker-pool-settlement-guarded-registration.json)

The separate QuickJS/WebAssembly diagnostic uses the same functions
under a deterministic virtual clock. The exact frozen Linux/Node
fixture remains the reference for the original eleven checks and
process-level unhandled rejections. The guest reproduced four authored
settlement control outcomes, including their negative messages, before
running four archived answers. [Diagnostic and isolation scope](../reports/2026-12-13-quickjs-worker-pool-settlement-diagnostic.md)

A second guest run applies the same three checks to two originally
silent replies and one thinking-off comparison. Silence in the
original fixture still has an unset frozen verdict.
[Exact follow-up checks](../reports/2026-12-13-silent-pool-quickjs-results.md)

For a bounded virtual-time assertion, record the runtime interrupt flag
separately from any reported pass or failure. A JavaScript assertion can
catch an execution interrupt and return a failed check. Treat that result
as a resource stop. A failure to settle can be observed independently when
the guest has exhausted its scheduled timers and promise jobs and the
runtime reports no interruption. Calibrate both paths with a deliberate
loop, a deliberately pending promise and a valid delayed response.
[Observed controls](../reports/2026-12-14-worker-pool-quiescence-and-interrupt.md)

Ten original worker-pool assertions also ran one at a time in
fresh guests for the two archived responses whose Node runs
returned no grade. The outcome records keep assertion failures,
unsettled promises and guest cleanup failures distinct. The
process-level unhandled-rejection field remains unset.
[Exact independent assertions](../reports/2026-12-13-compact-and-8b-independent-pool-assertions.md)

## Model-authored tests

Record the number of tests that actually ran. An empty successful exit
earns no test-execution credit. Preserve separate receipts when mapping
an import, adding a runner entry point or combining delivered code and
test fences. Count independent verdicts by test group, with a failing
subtest failing its group. A green model-authored suite cannot replace
the independent groups for the same candidate.
[Examples from the router-v1 archive](../reports/2026-12-13-router-authored-test-cross-check.md)

## Failed-read recovery saves

Review the exact `retry.saved.py` produced by the private editor trial.
For a completed recovered arm, stage that file unchanged by supplying its
reviewed SHA-256. The source hash must also match the wire evidence. Use
the existing Linux isolation runner with the prepared directory.

```text
python scripts/failed_read_trial.py stage-grade local-data/lantern-recovered REVIEWED_SHA256
python3 scripts/run_isolated.py --directory local-data/lantern-recovered/grading --output local-data/lantern-recovered/grade.json
```

The five independent behavior groups check changed progression, saturation
for large attempts, negative values, invalid argument types and exact result
type. The omitted and unchanged arms use starting-versus-saved bytes for
their no-edit checks. File recovery, scope changes and early tool proposals
are recorded separately from code behavior. The staged empty model-test
file means the prompt requested no generated tests. Model-authored saves
still require isolated execution before a behavior score is assigned.

## Canvas editor saves

Review the exact sealed JavaScript and run
`scripts/prepare_canvas_browser_grade.py` with its SHA-256. The preparation
checks the completed capture and rule revision. For the follow-up it also
links the same model, preceding wire range and operator transition. It
stages only the frozen HTML, exact saved JavaScript and an input manifest.
Missing fresh reads and changes outside the target stay visible in that
manifest, independently of browser behavior.

```text
python scripts/prepare_canvas_browser_grade.py changed-rule SCOPE --reviewed-script-sha256 REVIEWED_SHA256
```

With a qualified Linux CPU-only Playwright installation and pinned Chromium
headless shell, run the prepared directory using the Linux paths. Start with
both authored controls and the old-rule regression before running saved model
code. The launcher never runs on Windows. It checks separate network,
process and mount namespaces, keeps Chromium's own sandbox enabled and
serves only the two sealed assets. It tries ten existing browser behaviors
under a 60-second wall ceiling and writes the evidence to a new file.
An infrastructure failure has no browser observation.

```text
python3 scripts/run_canvas_browser_grade.py SCOPE/browser-grade-changed-rule \
  --output SCOPE/changed-rule-browser-result.json \
  --site-packages PLAYWRIGHT_SITE_PACKAGES --browser HEADLESS_SHELL \
  --browser-sha256 HEADLESS_SHELL_SHA256
```

Use `--library-dir` for a verified private directory of shared libraries.
The grader mounts it read-only and sets the library lookup path only
inside the namespace. Use `--probe-runtime` with a fresh output file to
verify loader and version information without opening the page.

The lab staged Chromium 159.0.8154.6, Playwright 1.65.3 and the Ubuntu
shared libraries under `E:/llm/tools/grading/canvas-linux-chromium-1255`.
The Linux renderer scored both authored saves 10/10 and the old save under
the changed rule 6/10. The earlier renderer exited before checking any
behavior when thread creation failed. Increasing the browser's inherited
per-user task ceiling from 128 to 192 fixed the launch in the matched
two-CPU arm. The browser scope stayed at 128 tasks and 512 MiB, with a
measured peak of 99 tasks and about 432 MiB. [Isolated renderer controls](../reports/2026-12-11-tandem-stock-complete-and-canvas-linux-controls.json) · [Verified portable runtime](../reports/2026-12-11-canvas-portable-linux-runtime-and-stock-resume.json)

## Supplemental CSV chunk diagnostics

The [CSV chunk diagnostic](../benchmarks/checks/csv-chunks-v2/README.md)
uses the original streaming CSV prompt and adds 32 checks for multiple
chunk boundaries and empty chunks inside the iterable. Keep these
results separate from the original 120-check score. Archived responses
enter this cohort as post-review diagnostics. Future model-facing
requests use the same frozen prompt with the check data kept outside
the input.

The separate Windows WASI diagnostic uses the unchanged v2 case loader
and scoring loop in a mount-free Python 3.12 guest. It reproduced
three authored controls before grading twelve archived candidates.
The original namespace wrapper and its Linux verdicts retain their
own scope. [WASI results and qualification](../reports/2026-12-13-csv-v2-wasi-archived-results.md)

## Screening false positives

The 13 December compact Q4 inventory retry passed the 4.50 GiB Windows
entry check and reached the WSL launcher. Available RAM fell below the
3 GiB running floor during cold guest startup, before it created the
sandbox's work directory. Preserve the terminal receipt without an
isolated grade. On a later retry, allow enough time and headroom to
verify guest startup and completion as separate stages from entry.
[Cold WSL startup measurements](../reports/2026-12-13-compact-q4-cold-wsl-ram-stop.json)

On24October the legacy JavaScript coding grader rejected a local scheduler
function named `process()` through a lexical capability filter. Source review
confirmed that it did not access Node's global process object. Preserve such
a screening result as review-required, not an observed malicious action or a
behavior-test failure. The separately recorded recheck used the exact unchanged
response hash, identical frozen behavior checks and the existing VM/OS resource
isolation; only that one name check was bypassed for that reviewed artifact.
Actual execution then exposed duplicate scheduling (10/11 checks), so the task
still failed. Keep both grader hashes/results and the reason for selection.
Never disable capability screening generally or edit model code to obtain a
better score. See the24October Qwen model report for the measured example.

## Preserve passing scores alongside newly exposed bugs

The24October native Qwen Q4 JavaScript answers pass the frozen worker-pool
11/11 and merge8/8 checks, then fail source-motivated isolated diagnostics.
A synchronous second initial worker can throw while an earlier worker is
pending; later completion wrongly starts new work. Replacing an array with
an object can wrongly merge old numeric-index fields. These cases are absent
from the frozen suite. Keep the original passes and separately identify the
new test preparation time, exact unchanged response/grader hashes, isolation
and results. They are post-review diagnostics, not held-out tests or a
retroactive scoring change. Add such cases only in a separately versioned
future benchmark applied consistently to candidates. See the24October Qwen
model report for evidence.

## Smoke wording is not a quality benchmark

The existing smoke asks `Reply with exactly READY.` while old report checks
expect the literal `READY` without a period. Because the prompt itself ends
with that period, `READY.` is ambiguous evidence of a formatting mistake.
Preserve the actual request, answer and historical literal-check result, but
do not count this punctuation alone as an instruction-following defect or a
reason to reject a model. The current smoke only gates nonempty transport.
Use an explicitly quoted target in a separately versioned future format test;
do not rewrite a request after seeing its response.
