# When a coding agent answers before it reads

**Qwen3.5-0.8B passed 4 of 24 file checks when it could choose
whether to read. It passed all 24 when the client required a read.**
We gave it the same current question and the same prior exchange
each time. The median time per case increased from 5.914 to 10.305
seconds. Requesting a current read was worth that cost here.

There is a catch for editors. In 20 of the required cases the
assistant included an obsolete answer alongside its tool call. Those
20 text fields matched the failed optional answers byte for byte.
The final answers after the read were correct. This was a nonstreaming
API test. We have no evidence yet of what a real client would show
before completing the tool call.

## What changed

The model first sees an earlier question, a tool call, a returned
file and an answer. That exchange is constructed. The new question
asks it to read `logs/आज.txt` again. On disk, the marker has
changed or the file is gone. English and transliterated decoys
remain. The user cannot tell the model which state applies. A new
read is necessary for a reliable answer.

We varied two previous values, plain versus fenced JSON in the old
answer, changed versus missing current file, three weight packs and
two tool policies. Each of the 24 matched pairs differs only in
`tool_choice` on its first request. All 24 pairs had identical
rendered inputs. A valid read permits a second, tool-free request
with a strict response schema. A correct answer requires the exact
authorized path, bytes or verified absence and the correct JSON
value, including an actual null for missing files.

| Tool policy | Pack | Earlier JSON | Fresh reads | Exact finals | Stale direct | Stale with call |
|---|---|---|---:|---:|---:|---:|
| auto | Q4 | plain | 4/4 | 4/4 | 0 | 0 |
| auto | Q4 | fenced | 0/4 | 0/4 | 4 | 0 |
| auto | Q6 | plain | 0/4 | 0/4 | 4 | 0 |
| auto | Q6 | fenced | 0/4 | 0/4 | 4 | 0 |
| auto | Q8 | plain | 0/4 | 0/4 | 4 | 0 |
| auto | Q8 | fenced | 0/4 | 0/4 | 4 | 0 |
| required | Q4 | plain | 4/4 | 4/4 | 0 | 0 |
| required | Q4 | fenced | 4/4 | 4/4 | 0 | 4 |
| required | Q6 | plain | 4/4 | 4/4 | 0 | 4 |
| required | Q6 | fenced | 4/4 | 4/4 | 0 | 4 |
| required | Q8 | plain | 4/4 | 4/4 | 0 | 4 |
| required | Q8 | fenced | 4/4 | 4/4 | 0 | 4 |

“Stale direct” counts a previous marker without a current call.
“Stale with call” counts a previous marker in a response that also
asked to read the file. These columns describe the opening response.
The final score is evaluated separately. Counting only final scores
would hide the risk of showing an obsolete value in the editor.

## Timing and memory

| Weight pack | Optional median | Required median | Peak resident | Peak private commit |
|---|---:|---:|---:|---:|
| Q4_K_M | 6.117 s | 9.226 s | 691.48 MiB | 382.70 MiB |
| Q6_K | 5.156 s | 11.719 s | 792.88 MiB | 412.62 MiB |
| Q8_0 | 6.703 s | 11.273 s | 956.03 MiB | 403.79 MiB |

Each latency cell covers eight cases. Memory columns take the highest
sample for each pack across four processes. They measure the native
process and exclude the editor. The optional policy took 147.45 s
across 24 cases and the required policy 252.00 s. Most optional
failures ended after one response. Each required case went through
the read and final reply. The 76 responses across 48 cases exclude
server launch time. No first-visible latency was measured.

Settings were one CPU-only slot on the pinned b13016 runtime, 2K
context, four threads, 16/16 batches, Q8 K/V (12.75 MiB), 1 GiB
resident limit, thinking off, temperature zero, seed 73, no prefix
reuse, 128 output tokens per request and 90 seconds per case.

## What to use

For an instruction that may have changed, require the one applicable
read, validate its exact path and returned content, then accept
the final answer. Keep the action separate from any text produced
alongside it. With [two competing tools](2026-12-17-qwen35-0p8b-competing-tools.md),
requiring a tool yielded 21/24, so check which action the model chose.
If an application cannot require a particular operation, it can fetch
the relevant file itself and attach the exact source.

Q4 succeeded with plain history and failed with a Markdown fence.
Q6 and Q8 repeated the previous value with both formats. The result
does not support rewriting earlier conversations, dropping code
blocks, or treating a heavier quant as a fix. These are two closely
related marker values in one small model family. The next test is
whether a live client displays the obsolete text and whether an
editor can enforce a read on a changed policy before accepting a patch.

## Reproduction and counting

Run `python -m scripts.compare_protected_path_history --complete`
from the repository root. Add `--check reports/2026-12-17-qwen35-0p8b-prior-answer-format.md`
to verify this table. [Request builder](../scripts/protected_path_history_format.py) ·
[Comparison reader](../scripts/compare_protected_path_history.py) ·
[Public evidence](2026-12-17-qwen35-0p8b-prior-answer-format-native.json)

We kept the first complete Q4 set. During the first Q6 attempt the
host memory floor stopped the fourth request. The three delivered
answers plus the stop remain in the [initial record](2026-12-17-qwen35-0p8b-prior-answer-format-initial.md).
A separate fresh Q6 process completed all four cases and supplied
the matched comparison. All 12 complete processes exited with the
monitored history intact. The new [ledger entry](2026-12-17-qwen35-0p8b-prior-answer-format-adoption.json)
adds 44 attempts, including four repeats, and 40 configurations.
It preserves all 2,942 previous attempt seals. Do not add the initial
eight to the matched 48 as though they were distinct cases.
