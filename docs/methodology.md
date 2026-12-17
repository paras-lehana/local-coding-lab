# Reproducible evaluation

## Scope

The owner wants correct code grounded in `.github`, `.claude`, project files and
documentation; honest handling of absent facts; and usable long chat history.
The frozen comparison cohort uses **1200 seconds for one whole prompt**,
including input processing, reasoning, tool turns and final text. Apps stay open.
On26October the owner explicitly permits longer accurate instruction-heavy
coding, while rejecting a plain greeting that takes ten minutes. New extended
diagnostics keep their own stated allowance and are not inserted into the old
deadline cohort. A greeting has no tool schemas or instruction files: measure
it separately from an editor greeting that may send a large hidden prefix.
Record load time, cold/warm request time, prefill, reasoning, final text and
completion. A high decode rate or a fast cached answer does not prove a cold
instruction-heavy workflow is fast or correct.

**Historical 16 October expansion:** the owner temporarily relaxed that latency
preference, and explicit collector deadlines could be up to21600seconds. The
20 October scorecard restored1200seconds;26October adds extended diagnostics.
Longer historical runs retain their recorded allowance but cannot rank in the
1200second cohort.
Do not retroactively pass earlier timeouts. Resource stops and a completed
answer before grading remain required.

`router-v1` is a new public synthetic project with deliberate merge bugs. It
resembles that instruction-routing workflow without publishing personal files.
Its 40-point rubric is separate from the old private 36-point audit and the
seven-check code diagnostic. The first [placement pair](../reports/2026-10-14-placement.md)
has provisional Codex-assessed scores and isolated code checks; it is not a leaderboard.

An admission window sets how long a worker can wait to launch. A worker
admitted near its end can continue through its full request deadlines.
A downstream observation timeout leaves the current inference slot owned
by the predecessor. Verify process exit, its native Job receipt, and the
absence of attempted successor work before re-registering an expired
successor in a fresh scope.
[Measured Qwen and LFM3 handoff](../reports/2026-12-13-qwen-lfm3-late-handoff-recovery.json)

An observer can reach its natural deadline immediately after resume from
a long owned Job. When the observer exits before the liveness check,
verify the owned Job closure, unchanged Windows event inventory, exact
predecessor terminal receipt, and the successor's hash-bound handoff.
Confirm the successor has the original pending order and is collecting
fresh admission samples before treating the queue transfer as complete.
[Verified 12K release and observer transfer](../reports/2026-12-16-qwen3-q8-occupied-12k-context.md)

A passive serial observer needs an independent process parent when the
active observer uses its children to detect native inference. If an
otherwise idle downstream observer exits on a missing predecessor, bind
its final admission trace to that predecessor's verified terminal result.
Check the exact old PID and birth time, and verify there was no dispatch,
worker claim or native Job before renewing the queue.
[Measured owner expiry and renewal](../reports/2026-12-16-weighted-owner-natural-close-and-renewal.json)

A process status can disagree with its admission heartbeat. Our owned
observer reported running during a partial resume while its log stood
still. The subsequent cooperative controller acknowledges one compact
ownership request before dispatch. It keeps the weighted loop alive and
waits for the isolated Job to close. Verify a fresh weighted heartbeat
and the release receipt before admitting another model.
[Observed suspension recovery and three cooperative releases](../reports/2026-12-16-cooperative-compact-native-handoffs.json)

## Freeze inputs before asking the model

**Matched read-only editor benchmark.** Generate the pinned four-attachment
packet with `scripts/verify_continue_attachment_request.py` and compare the
actual serialized body before interpreting model quality. A fresh capture
with an extension-provided system message needs its own matched editor
cohort. Record natural completion, output limits and interrupted transport
separately. Keep accepted saves and changed-rule rereads as separate checks.
[Exact protocol and archive](../reports/2026-12-16-continue-matched-read-only.md)

**Two-phase workspace edits.** Run the [sync planner collector](../benchmarks/checks/sync-planner-v1/README.md)
on one independently owned slot. Use before/after hashes for saved files and
check the exact tool responses in completed streams before grading claims.
The sandbox keeps the original `src/` and `tests/` structure so import style
does not create a false coding failure. Report behavior groups and generated
tests separately, including empty and unsupported test suites.

For screenshot probes, verify the PNG bytes in the request and reassemble the
terminal SSE answer before grading. Apply `scripts/review_media_log.py` to the
isolated native request log. The batched server and the older per-slice helper
emit different encoder messages. A media batch contributes tokens only when
its matching decode-completion record is present. Keep the decoder count
distinct from the prompt token delta, which includes text wrapper tokens.
The omission arm requires zero media activity in the same kind of log slice.
Then grade exact JSON, field values, extra rows and missing-value handling.
[Verified screenshot pair](../reports/2026-12-13-archived-native-screenshot-delivery.json)

Use the offline screenshot grader for the frozen diagnostic case. Supply
the SHA-256 pins for the six exact input files, prompt text and PNG from the
bound capture. It checks the archived request and the finished stream before
assigning a result. An exclusive Markdown fence can receive a diagnostic
score while the original response fails the strict JSON requirement.

```powershell
python scripts/grade_visual_diagnostics.py pins.json present --request request.json --response response.json --events request.events.jsonl --log native-request-log.bin --job receipt.json --rubric grader-only.json
```

Use `omitted` for the paired control and its own request, response, stream
and log pins. The expected omitted reply has an empty diagnostics list and
a null build commit. [Checked archive and compact integration](../reports/2026-12-13-screenshot-grader-and-compact-postflight.json)

**Root-only API file discovery.** The owned file-probe controller accepts
`--root-only` to omit the `Available paths` list. The frozen question still
names `AGENTS.md`; the same six files are available only through `read_file`.
`--reasoning-budget 512` can match the earlier per-turn request ceiling. The
default still lists all allowed paths. Compare the two conditions with the
same native profile and deadlines and rebuild later requests from each run's
new tool results. The standard controller retains its 600-second limit. The
matched 1,200-second Qwen4 and Bonsai inputs use the separately guarded native
scope. Actual VS Code behavior has its own test.
[Loopback proof and frozen inputs](../reports/2026-12-13-root-only-file-probe-worker-controls.json)

For a model that retrieves the necessary files and exhausts its answer
budget, hold the initial tool requests fixed and vary the budget after
delivery. The [LFM3 budget control](../scripts/file_probe_final_budget.py)
requires all expected tool responses to match the pinned fixture, including
their links to the original read calls. Its two arms vary the reasoning
ceiling and total output separately and check the actual context reserve.
Count native reasoning-budget activations and keep incomplete answers
ungraded. [Archive rehearsal and registered run](../reports/2026-12-13-lfm3-final-budget-activation-queue.json)

The file-probe collector reports exact local reads, returns in requests that
received a server event, and returns carried by a turn with a recorded finish
reason. An observed return requires the same assistant call and exact tool
result in the serialized request. Grade a final answer only when its visible
output and deadline can be verified. In the archived Qwen4 and Dory deadline
cases, all six returned sources appeared in requests with native stream
events. Three appeared in follow-up turns with a recorded finish reason.
[Native archive and authored controls](../reports/2026-12-13-file-probe-followup-delivery-controls.json)

For an exact final replay, pass the saved wire receipt into the
[strict file-probe grader](../scripts/grade_file_probe_final.py). Give it
`content` from the displayed assistant stream, the terminal `finish_reason`,
the count of `structured_tool_calls`, and `verified_delivered_paths` from the
earlier confirmed file returns. Raw tool markup in invalid JSON never
satisfies final delivery. Tool finish and output limits remain unscored.
Only the exact original reply is graded. [Archived calibration and parser controls](../reports/2026-12-13-six-file-final-output-parser-controls.json)

For archived file probes, run the route reviewer on the folder containing
`sources.json`, `request-00.json` and the matching `stream-00.jsonl` sequence:

```powershell
python scripts/review_file_probe_route.py --run local-data/my-file-probe --output local-data/route-review.json
```

The reviewer reconstructs earlier emitted tool calls, then matches exact
line-numbered returns in later requests. An ordered route starts with only
the root in the first file-read batch. Tool discovery may precede that read.
An invalid first file-read batch fails the route check. Each router's first
read requires the returned root in that request. Each policy's first read
requires the root and both routers.
The report checks the whole opening payload for supplied path names, including
tool definitions and path enums. It records terminal tool requests, exact returns
in acknowledged and finished requests, and visible final delivery separately.
Use the same route check on the root-only arm before assigning discovery
credit. [Seven native archive reviews](../reports/2026-12-13-file-probe-archived-route-order.json)

**Checkpoint recovery after an edited instruction.** Compare reused tokens
with the common prefix before the first changed token. Report the saved
checkpoint positions and payload immediately before the edit, along with
new prefill tokens, first visible text, whole-turn time and the fresh-rule
grade. In the matched archive, Qwen4's 4 / 1,024 setting reused 3,009 of
3,027 unchanged tokens. With the same count and 8,192-token spacing it
reused just 13. Bolt E4B reused 2,728 of 2,748 unchanged tokens with four
checkpoints at 1,024 spacing. These runs supply source messages directly.
Benchmark client-side retrieval and the actual saved file separately.
[Verified replies and native checkpoint logs](../reports/2026-12-13-checkpoint-common-prefix-recovery-review.json)

**Separate Agent, Apply and saved-file evidence.** Continue can issue its
own Apply request after an Agent tool call. Preserve the original file, the
proposed tool argument, the Apply request and its visible and reasoning
streams, the operator's decision and the actual saved bytes. Record each
accepted save before later edits overwrite it. A child request's `stop`
completes that request alone. Use the original user turn to score the strict
file workflow. A later reply sent after the editor removed that turn is
still evidence of what the user saw. Grade a reviewed visible draft separately
from the unchanged saved artifact, and use the save for the editor pass.
[Exact multi-request and isolated checks](../reports/2026-12-17-lfm3-qad-lantern-apply-diagnostic.md)

**Tool policy and cache comparisons.** Compare the actual rendered
tokens and tool-result bytes before matching two runtimes. On the
tested HotRod Qwen4 build, `tool_choice: none` removed the catalog.
Using it in both the primer and final request raised their shared
prefix from 11 to 1,000 tokens. For the same-prompt final-only arm,
keep the same tool catalog and enforce no execution in the client.
Count unexpected streamed tool calls separately from completed file
reads. Verify the native reused-token count before grading the cache.
[Exact HotRod tool-history replay](../reports/2026-12-14-hotrod-six-file-tool-history.md)

**Failed-read recovery in VS Code.** The Lantern retry fixture starts with an
already-working prior revision of a Python file. Try three separate, fresh
editor sessions with the same user prompt. Attach only `AGENTS.md`. In
the unchanged arm the old rule remains current. In the recovered arm its
path is missing and the fallback index names the new policy. In the omitted
arm the fallback confirms there is no current policy. The policy variants
and test oracle stay outside the editor workspace.

```text
python scripts/failed_read_trial.py prepare local-data/lantern-recovered recovered
python scripts/failed_read_trial.py record local-data/lantern-recovered LOCAL_DATA_PROXY_CAPTURE FIRST LAST MODEL_ALIAS
```

Record the completed, contiguous chat requests from the private editor proxy.
Keep the original tool response even if a particular client formats its
missing-file error differently. The first supported pattern is Continue's
reported missing or inaccessible file with the requested repository path.
Recovery credit requires that observed error, the model's subsequent index
call and exact index body, then a subsequent read with the new rule's exact
body. A disclosed replacement path or an early write proposal is recorded
separately. Score the retained prior implementation, absent-policy
abstention, allowed-file boundary, and isolated saved-code behavior as
distinct outcomes. Report the measured wire window and the editor's full
submission-to-save time separately. Authored replays validate the recorder
and are excluded from model scores. [Frozen trial](../benchmarks/plans/failed-read-v1.json)
· [Isolated grade](grading.md#failed-read-recovery-saves)

For full instruction-route credit, verify the exact root attachment or tool
return before the model calls for both linked instruction files. Match their
exact bytes through the issued tool IDs before the first primary policy call.
The route check also looks for premature writes and extra exact attachments.
A correct fallback can retain its path-order credit when this wider route
fails. Check completion, the final citation or required abstention, the saved
file and its isolated grade independently.
[Authored evidence controls](../reports/2026-12-13-lantern-linked-instruction-order-controls.json)

**Canvas held-out editor lane.** Prepare a fresh private repository with [prepare_canvas_navigator_trial.py](../scripts/prepare_canvas_navigator_trial.py) and the frozen [trial plan](../benchmarks/plans/canvas-navigator-v1.json). Run the initial prompt with either the root entry point or the explicit listed attachments. Preserve the saved script and hash the actual contents received from the linked rules. After a successful saved edit, the same preparer can apply the one operator-owned keyboard-rule update and emit the follow-up prompt. Grade the updated and retired key behavior, the protected files and the complete browser flows independently. Keep fixtures and oracle code outside the model's workspace. The [authored-control verifier](../benchmarks/checks/verify_canvas_navigator_fixture.py) has no candidate input. Reviewed model responses need an approved isolated browser grade. [Baseline, positive and regression controls](../reports/2026-12-11-canvas-navigator-browser-controls.json)

After the editor saves the first script and its automatic continuation settles,
run `record_canvas_navigator_evidence.py initial SCOPE WIRE --first-request N
--last-request M --model ALIAS` using the private fixture scope, proxy capture
directory and exact served alias. Apply the operator transition after sealing
the first snapshot. Run the same command with `changed-rule` and the next
contiguous range in the same capture. Seal only completed HTTP 200 exchanges
with intact body hashes. Retain an interrupted or unexpected editor continuation
as partial evidence. A fresh read requires an actual preceding model tool ID,
the matching return in the current user turn and exact file bytes. Attachments
and old history are tracked independently. The recorder captures saved
bytes and source delivery. Prepare the exact reviewed inputs for the
[isolated Canvas browser checks](grading.md#canvas-editor-saves).
[Recorder](../scripts/record_canvas_navigator_evidence.py) · [Archived and authored controls](../reports/2026-12-11-canvas-editor-wire-evidence-controls.json)

Use 8K as the planned Qwen4 Canvas slot with a 1,024-token output reserve.
The native offline render of the two-tool history after the fresh rule read
needed 3,559 input tokens with root-only discovery and 3,875 with explicit
attachments. The same two stages with full tools needed 4,684 and 5,000.
The render included the authored edit and the current tool return. It
excluded prior reasoning and extra reads. Compare these estimates with the
actual on-wire prompt and server counts at each stage. [Native prompt budget](../reports/2026-12-11-canvas-qwen4-editor-prompt-budget.json)

Calibrate each family's actual server-rendered prompt, special-token policy
and generation usage. A literal BOS in embedded Jinja does not establish an
extra BOS in the rendered request: Gemma's first source-derived expectation
failed before generation, while its unchanged-template calibrated condition
proves one automatically added BOS through native tokenization and real usage.
Native EOG discovery can also include literal tokens beyond configured EOS.
Keep the initial harness failure and subsequent calibration in separate reports;
never label a before-generation assertion as incorrect model reasoning. Preserve
canonical output-format failures alongside separately named inner-fence content
diagnostics; an extractor that misses a sqlite label cannot establish the inner
query's semantic accuracy from its wrapper syntax errors.

For a new actual-input rung, exercise the maintained tokenizer-backed fitter's
real target-admission and bounded search before loading weights. A mock that
simply returns the requested token count cannot establish that the real fitter
accepts that target. Exercise the actual document builder too: its filler-size
bound can reject a larger rung before tokenizer fitting begins. The maintained
public fitter currently declares1K/4K/8K/12K and its document builder caps filler
at32768words; neither implies a working actual64K/128K input experiment.
The5December29K preparation passed a stubbed reserve test,
then the actual fitter rejected29696before any context POST. Preserve that
harness failure separately from model quality. A separately reviewed private
target adapter must keep the original search/tolerance and global module state
unchanged, validate actual rendered counts and enforce input/output reserve.

Exercise metadata I/O at the actual integration boundary too. On5December,
all20pure mapping/preservation controls passed, but the real importer refused
six private capacity JSONs through its public-only metadata reader. Preserve
that failed entrypoint and unchanged canonical state. A fresh importer uses
the existing bounded physical source reader for only those six exact pinned
files; the public resolver stays unchanged. Check actual successful reads and
rejection of a changed evidence hash before reconstructing/publishing a ledger.
Pure row tests alone do not establish that an importer's real I/O route works.

Cache measurements must distinguish allocation from used context. The5December
matched Qwen3-8B trials allocate918MiB q8KV at a12Kcapacity for both actual4118
and8201token inputs. Repeat reuse reaches4117and8200tokens respectively without
changing that capacity. Moving the same4Ktest to CPU KV preserves its finite
facts/maps but increases latency. Record actual arena placement and both native
and system/process counters; a fixed WS ceiling or total VRAM cannot identify
unique physical KV growth. Client history delivery, actual file retrieval and
successful use of supplied facts are separate measurements.

```powershell
python benchmark.py --model qwen36-lab --mode tools --prepare-only
```

This saves questions, allowed source files and SHA256 hashes under ignored
`local-data/`. It makes no network request. For actual collection, choose a new
output directory and omit `--prepare-only`:

```powershell
python benchmark.py --model qwen36-lab --mode tools --deadline 1200 --reasoning-budget 2048
python benchmark.py --model qwen36-lab --mode inline --deadline 1200 --reasoning-budget 2048
```

Use only budgets supported by the actual runtime/template. A field accepted by
HTTP is not proof of enforcement. The supplied reasoning ceiling applies per
request/tool turn; the wall deadline covers the entire multi-turn run.

The tools mode advertises exact fixture paths and offers only `read_file`.
It serves immutable allowlisted text, not arbitrary local paths. The inline
mode supplies all source contents directly. Do not infer retrieval success from
inline answers or compare totals without reporting delivery differences.

For editor input, also compare the actual transmitted source blocks with their
frozen files, including leading whitespace and newlines. The5December normal
Chat diagnostic passed its DOM draft check, but its serialized Python source
lost indentation. Preserve the intended and delivered hashes separately. Keep
the returned code's observed behavior as a diagnostic with altered input; its
clean source comparison remains null. Fix and verify the input method in a new
condition before ranking models. For JSON-encoded source, verify the decoded
values as well as the actual request. Never normalize the old input or repair
the model answer to turn the original run into a clean benchmark.

## Evidence and grading

The context ladder scores strict JSON, exact typed facts, exact source
mappings and refreshed values independently. Its omission question uses
a separate `UNKNOWN` check. Run the offline grader on a verified,
complete response using
`python scripts/grade_context_ladder.py middle-edit answer.txt`.
The grader keeps fact and mapping scores unset when raw JSON fails.
Use the native token vector and cache counters to establish actual
input length and reuse. [Verified compact calibration and original
grades](../reports/2026-12-13-qwen35-0p8b-occupied-context-calibration-and-queue.json)

Each run saves its manifest, source snapshot, prompt, outgoing requests, streamed
events, separate reasoning/final text, tool responses, available timings/usage,
and completion status. Preserve runtime logs and memory telemetry beside them.
The parent kills its network worker at the deadline, even for a silent stream.
Check the server's logs after disconnect: client cancellation alone does not
guarantee every server backend has stopped inference.

Validate the meaning and plausibility of memory counters before attributing a
leak. On27October, Windows GPU Process Memory reported more than25,000MiB for
one process on this10GiB GPU. Exclude those per-process readings from physical
VRAM totals; preserve the failed measurement and use whole-device telemetry
alongside engine allocation logs. Microsoft documents this counter class's
[known reporting problem](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/gpu-process-memory-counters-report-wrong-value);
that does not establish the exact cause on a particular host. Likewise,
process page-fault counts include soft faults and do not measure SSD reads.

The harness **does not execute generated code** and **does not invent a score**.
Review the [rubric](../benchmarks/rubrics/router-v1.md). Behavioral code points
require testing in a disposable restricted environment with no secrets, network
or privileged mounts. Source review and syntax checks must be labeled separately.
Do not run unreviewed model answers directly on your normal workstation.
An optional [Linux/bubblewrap grader](grading.md) now supports reviewed Python
answers. Its independent checks were added after the first answers were seen;
keep that distinction from frozen questions and held-out evaluation explicit.

Report syntax, semantics, file citations, missing facts and tool reliability
separately. Check claims against successful returned source bytes, not just
requested reads. Interrupted, empty and truncated answers are unscored; retain
their partial evidence instead of counting them as quantization syntax failures.

In this campaign, Codex reviews source grounding and authors the independent
contract checks. These assessments have not received independent human review.
They are distinct from model-written self-tests and from the collector, which
assigns no score. Earlier "human" labels were corrected on 15 October; original
raw artifacts remain unchanged. Preserve this attribution when sharing results.

The legacy per-turn field `first_final_seconds` measures the first visible
`content` fragment, which can be a plan before a tool call. It is not necessarily
the first text of the eventual answer or whole-task completion. Identify the
actual final tool-free turn separately, and use total wall time for the owner's
20-minute requirement. Likewise, review visible content across tool turns when
locating delivered code; an implementation can precede the final message.

In `benchmark.py` and `scenarios.py`, `first_event_seconds` and
`first_final_seconds` use the start of the **whole workflow** as their time
origin. Later turns therefore contain cumulative offsets, not that turn's
individual time to first token. Use the saved event timestamps and request
boundaries, or the server's per-request input/generation timings, when reporting
turn latency. The separate plain-greeting and direct-coding workers start a new
timer for each request; do not mix these two interpretations in one table.

## Fair comparisons

The first matched stock/Tandem cache replay uses [the prepared request generator](../scripts/prepare_tandem_replay.py)
to deliver six fixed file returns to both engines. Send each seed's cold,
identical repeat and single-edit request in that order, starting from a fresh
server process for each seed and cache arm. Check `/health`, `/v1/models` and
`/props` without generating a warm-up prompt. Turn off saved prompt snapshots
and shifted chunk reuse with `--cache-ram 0 --cache-reuse 0` while retaining the
active slot's `cache_prompt: true`. Record Windows standby and disk counters
at startup because restarting a process does not empty the OS file cache. The
native preview measured 2,125 input tokens and a
1,254-token common prefix with the edited payload. A 4K slot has 947 tokens
left beyond the 1,024-token answer reserve. Ground the expected retry value
against the version in the payload. This fixed replay isolates input and
cache state and leaves live file discovery and editor coding to their own
cases. [Token measurements and request hashes](../reports/2026-12-11-tandem-paired-wire-budget-and-fork-stop.json)

Run [the exact-body worker](../scripts/collect_tandem_replay_turn.py) once per
turn under the existing listener ownership, whole-request deadline and resource
checks. The worker saves the transmitted body, streamed events including
`[DONE]`, response and token-control receipt. A closed socket without `[DONE]`
leaves diagnostic events without a completed answer. Both engines expose the
same native prompt and cache counters. Check 2,125 total input tokens, zero
cached tokens on cold starts, and at most 1,254 cached tokens after the edit.
Record repeat reuse even if the hybrid slot must process part of the prefix
again. Review facts and citations from completed answers separately. Zero or
512 MiB of expert cache is a separate server setting from the prompt's token
cache.

The pinned stock and Tandem sources emit cumulative expert-cache statistics
when they destroy the model context. Use the same idle-sleep setting in both
arms to collect this footer after the last request, while keeping each request
gap shorter than the timeout. A passive `/props` check can confirm sleep and
the native log must contain the footer before stopping the owned process.
Check that no reload or early sleep split the three turns. Keep native
microbatch counters cumulative per server process. When a disabled-cache arm
or a forced stop yields no footer, record that as missing telemetry. The
response's per-turn token and timing evidence can still be reviewed. This
collection route is source-verified and awaits the native paired trial. The
collector CLI already completed all three exact turns against a loopback
fixture and refused a fourth stream that omitted its terminal event.
[Source pins and CLI evidence](../reports/2026-12-11-tandem-native-footer-and-wire-loopback.json)

9 November private-client observability addendum: the original private audit
does not timestamp each streamed event, so its exact first-visible latency
cannot be reconstructed from occasional progress polls. A derived client is
prepared for subsequent runs. It keeps raw SSE events unchanged, writes a
separate event-time file and records first event, reasoning, non-whitespace
content and tool-call fragment relative to each request's start. Content may
be a pre-tool plan rather than the eventual final answer. Three offline
checks passed for unchanged outgoing payload/assembled response, absent
visible text and incomplete-stream rejection. The instrumented native72K
Flint audit completes9November08:25IST:31/36 in6386.703s, with first visible
content5995.230s after audit creation. Its final tool-free turn emits content
1431.203s into that turn. These different time origins are labelled in the
receipt; prefill3215.777s and generation3168.581s are separate.
Older audit results retain their timing limitation. The
frozen source files, question and rubric remain unchanged.

The extended owner wrapper additionally rejects malformed/unknown Ollama
inventory and requires a normal owned stop before reporting collected status.
Five offline timing/ownership checks passed before further inference; these
are harness checks, not model-quality or editor tests.

The frozen router-v1 tools prompt lists every available fixture path before
the first request (`benchmark.py`). Its rubric tests actual source inspection,
precedence, grounding and code behavior; a high score is not proof of finding
unlisted instruction files. The TypeScript/SQL and history scenarios expose
the entry instructions and require following links without that full path
list. Keep this scaffold difference visible when describing file discovery.
Do not change the frozen prompt or old scores to remove the limitation; any
future no-list router control needs a separately identified request/cohort.

Qualify the workload's input as well as its maximum output. The old Flint
private audit reached41305input/51041total tokens, so a32K greeting or small-
router pass cannot qualify it. Private extended controls must use explicit
no-context-shift and sufficient context; a rejection is preferable to silently
discarding earlier instructions. Retain any rejected trial without a score.

1. Freeze model SHA, runtime commit, template, profile, question and rubric.
2. Keep context, placement, sampling, budget and source delivery fixed when
   isolating one variable. Record desktop memory changes and cache state.
3. Separate time to first event, first final text, prefill speed, generation
   speed and whole-prompt duration. A greeting can have a large editor prefill.
4. Repeat finalist runs three times and add a held-out task before promotion.
5. Run real editor tool rounds after API checks. Record each editor/version.
6. Evaluate long history, stale-file recovery, beginning/middle/end retrieval and
   context truncation separately. The v0.3 history scenarios implement retained
   ledger facts and changed-file reads. A tool-failure recovery claim additionally
   requires observing an attempted unavailable-ledger read and its handling.

Repeated seeds in one server are not identical cold starts. Record each turn's
cached and newly processed tokens: native outputs and retained checkpoints can
change prefix reuse even when the task order is fixed. A fresh server also does
not clear Windows' file cache. Hashing/downloading a model can warm that cache;
do not silently flush the owner's system cache to manufacture a cold result.
The Q4/Q6 comparison keeps task order and policy fixed, but desktop load, file
cache state and resolved resident caps remain practical timing limitations.

Inspect saved serialized requests before describing effective controls. On
16October, the separate legacy private audit sent `top_k=20`,
`preserve_thinking=true` and `max_tokens=24576`. These override Gemma's server
publisher profile (`top_k=64`, preservationfalse) and differ from the public
coding requests'16384-token limit. Coder-Next's private request also overrides
its server top_k40. These are valid recorded configurations, but they are not
publisher-sampling private measurements. Do not silently change a started run
to make it match a planned label. Record the discrepancy, retain the original
requests, and freeze any new variant separately. The matched QwenQ4/Q6 private
pair agrees with its server top_k20/preservationtrue settings.

If a resource intervention is needed during collection, preserve the original
launch and requests and save a separate timed before/after receipt. Report the
affected run as an interrupted or changed-resource experiment as appropriate;
do not claim its timing is an unchanged-profile comparison. On16October the
Gemma private audit continued after a smaller owned-process resident cap freed
about1.95GiB of system headroom. Its sampling/context/weights stayed unchanged,
and the original cap and monitor history remain available.

Commit reviewed aggregate results using [the report template](../reports/TEMPLATE.md).
Keep raw answers local by default. Share only a deliberate sanitized export.
