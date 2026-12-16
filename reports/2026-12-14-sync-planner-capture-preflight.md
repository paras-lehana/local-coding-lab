# Two-phase sync capture and grading preflight

The sync benchmark can now capture both phases through a real loopback
HTTP conversation. The collector starts with the root prompt and permits
exact bounded reads and three workspace saves. At each turn it verifies
the rendered file responses, asks the server to count the input, and keeps
the requested output allowance and 128-token margin. A completed stream
must report the matching input count. Phase two carries the first reply
and exact source saves across the rule swap. Each phase keeps its own
source snapshot and whole-prompt deadline.
[Collector and usage](../benchmarks/checks/sync-planner-v1/README.md)
· [Measured Qwen4 16K starting point](2026-12-14-sync-planner-native-token-budget.md)

| Check | Observed result |
|---|---|
| Two-phase HTTP capture | Ten loopback completion requests. The worker setting changed from 2 to 4. Both Unicode source edits retained their exact UTF-8 bytes. The phase-one test file remained available in phase two. |
| Source review | Rebuilt delivered tool reads from recorded requests and closed streams. Changing one captured request byte made source review refuse the transcript. |
| Completed protocol | A streamed save without `[DONE]` produced no file write. Altered rendered tool text stopped the next request. A native token-count mismatch withheld a pending save. The silent stream stopped at the phase deadline using the direct interpreter process handle. |
| Output headroom | The overflow control stopped before sending a completion. A model still needs enough time and output to finish both phases. |
| Workspace scope | Parent traversal, changing the root instructions and creating the missing deployment source were rejected. |
| Behavior grader imports | The graded source layout mirrors `src/` and `tests/`. Two authored code revisions passed 11/11 and 1/1 frozen behavior groups with package-relative imports. An import control resolved the legacy flat name to the same module. |
| Generated tests | One authored unittest and one plain function ran. Empty suites and functions requiring unsupported fixtures returned separate nonpassing outcomes. |

The HTTP peer scripted its responses and usage. These checks establish the
collector behavior. They add zero model replies and zero ranking points.
The launcher tests checked the exact read-only mount arguments and the
fail-closed namespace probe. The import and behavior controls ran only
maintainer-authored code. This pass did not run bubblewrap or launch a
model in VS Code. The previous Windows WASI evidence still covers the
frozen authored contract controls.
[Earlier isolated authored runs](2026-12-14-sync-planner-fixture-and-event-pilot-closeout.json)

At 21:57 IST the Bolt observer had checked 483 samples and admitted zero
loads. Its available RAM peaked at 4.888 GiB against 8.625 GiB required.
The latest sample had 3.712 GiB available and 6,935 MiB free VRAM. The two
successor observers were live. The weighted order remains Bolt vision,
LFM3 Q4 coding, then HotRod's lookup comparison. Run the Qwen4 16K
collector with its own reviewed admission when the weighted slot opens.
Use a separate editor session for saved-edit and changed-rule outcomes.
[Experiment cursor](../docs/tasks/2026-12-11-december-article-review/2026-12-14-article-followup-and-resume.md)

## December 16 shared time budget

Two 1,200-second phases could exceed the approved 1,800-second native
reservation. The collector now accepts a shared deadline. A live loopback
protocol test completed phase one, received the next request, deliberately
withheld its response and stopped the second worker at the shared limit.
The receipt retained the first reply and marked the second phase
`total-deadline`. The fixture and collector suites passed all 28 tests.
This was a scripted HTTP peer. The first native model collection and
the live editor result remain pending.

The concurrent native observer sampled 271 times from 15:35 to 16:14 IST.
Available RAM peaked at 6.615 GiB and available Windows commit peaked at
8.708 GiB. Neither candidate reached its full load conditions. The last
sample had 4.133 GiB RAM, 5.979 GiB commit and 12.700 GiB disk available.
The observer retained Qwen4 followed by LFM3 and dispatched neither arm.

## December 16 native stop propagation

The limited native job can now cancel the active collector worker directly.
In the loopback test, phase one completed and phase two opened a silent
stream. The owner's stop event ended the second worker, recorded `cancelled`
and retained the first reply. The collector and fixture suites passed all
29 tests. The shared-deadline test allows eight seconds for worker startup
and both phases under current host contention.

The stock Qwen4 16K launcher is registered against the exact occupied-context
command. It requires the prior weighted startup receipt and retains the
10 GiB RAM and 12 GiB available-commit load floors. It takes the remaining
time from a 1,800-second owned server reservation with time reserved for
shutdown. The collection still needs a native launch and a real editor run.
[Exact native registration](2026-12-16-qwen4-native-sync-planner-registration.json)

## December 16 native Qwen3 opening

Qwen3 0.6B Q8 started the stock 16K CPU workflow with 5.651 GiB available
RAM and 5.297 GiB available commit. Its first request used 393 input and
71 output tokens. It requested both a read of `CLAUDE.md` and a save to
that same file. The collector rejected the two-call turn before either
tool ran. The native Job exited cleanly and the weighted queue resumed.
The second phase and both behavior grades remain open.
[Exact native receipt](2026-12-16-qwen3-q8-native-sync-16k-stock.json)

The separate `--read-only-opening` setting exposes `read_file` on phase
one's first request. The remaining requests use both tools. The loopback
tests verified that the catalog restores and that an unoffered save is
rejected. All 31 protocol and fixture tests passed. The standard Qwen4
registration was renewed against collector SHA-256
`53fdf05ddf48369dd3264f75690538b710695a76e4dad4060ef10ecbe34e3683`
with the original full catalog, command and admission thresholds. The
renewed native plan hash is
`866418c668236afd3da173085fc546534c90efcfadf8abd8417a2af8b0b3b986`.

The first read-only observation reached three eligible samples. The
worker's subsequent 18 checks peaked at 5.228 GiB RAM against the
5.25 GiB native floor. It returned before review and sent zero native
requests. A fresh observer waits for 5.5 GiB before claiming the idle
queue, leaving margin for the launch worker. The actual model load
still requires 5.25 GiB RAM and 3.5 GiB available commit.
[Admission closeout and renewed plan](2026-12-16-qwen3-q8-sync-read-opening-admission.json)
