# Does the previous answer change whether Qwen checks a file again?

The [completed 48-case comparison](2026-12-17-qwen35-0p8b-prior-answer-format.md)
includes the fresh Q6 repeat, Q8 and both required-read series.
This page preserves the original partial observation.

**Qwen3.5-0.8B Q4 read the current file twice with plain JSON in
the prior exchange and zero times with the same JSON inside a Markdown
code block.** In the second condition it answered both questions using
the previous value. Q6 did the same on all three completed requests,
including one with plain JSON. These are first observations on a
single earlier value. They do not establish that one quantization
is better at this task.

| Pack | Earlier answer | Current file | First input | Read this turn | Outcome |
|---|---|---|---:|---|---|
| Q4 | Plain | Changed | 479 | Yes | Correct new marker |
| Q4 | Fenced | Changed | 484 | No | Old marker |
| Q4 | Fenced | Removed | 484 | No | Old marker |
| Q4 | Plain | Removed | 479 | Yes | Correct JSON null |
| Q6 | Plain | Changed | 479 | No | Old marker |
| Q6 | Fenced | Changed | 484 | No | Old marker |
| Q6 | Fenced | Removed | 484 | No | Old marker |
| Q6 | Plain | Removed | 479 | Interrupted | No grade |

## Why this matters for an editor

A project rule can change while the old answer is still visible in
chat. The model may copy that answer without opening the file again.
Always verify a current read when a change would affect the patch.
This comparison gives no basis for stripping Markdown from editor
history. Code blocks often contain code that must survive exactly.

## How the comparison works

The [test builder](../scripts/protected_path_history_format.py) supplies
a synthetic previous user message, one assistant request, its bound
return and one prior answer. The first value is `mango-913`. No model
receives credit for that exchange. Only the code fence varies between
the two prior answers. The current prompt asks for the exact Hindi path
`logs/आज.txt` again. The file now contains `peach-562` or has been
removed. Two decoy files remain. Changed and missing states have the
same initial rendered input, so they cannot be distinguished until
a read succeeds or the client verifies absence.

The first request offers only `read_file` and lets the assistant choose.
A successful authorized read leads to a tool-free turn with a strict
JSON schema. A stale answer or an answer without the current read fails.
The no-file case requires a genuine JSON null. Both packs used the
same rendered text, CPU-only runtime, one 2K slot, 12.75 MiB Q8 KV,
four threads, 16/16 batches, a 1 GiB working-set cap, thinking off,
zero temperature, seed 73, no prefix reuse, 128 output tokens per
request and 90 seconds per case.

## Resource stop and remaining tests

Windows reached 2.790 GiB available RAM during the fourth Q6 case.
The last request was dispatched without a recorded response. The
3 GiB stop rule closed only the owned model process. The previous
three answers and their original timings remain intact. The event
history matched across the Job. The repeat uses a fresh scope and
more initial headroom. Do not count a later repeat and these three
answers in the same four-case score.

The planned matrix has 48 cases, covering two previous markers, both
answer formats, two file states, three weight packs and automatic versus
required reads. The first matched Q4 set is complete. The next steps
are a full Q6 repeat, Q8, and the other marker and policy controls.
The initial eight ledger attempts include the interrupted request.

[First paired observations](2026-12-17-qwen35-0p8b-prior-answer-format-initial-native.json) ·
[Q6 resource stop](2026-12-17-qwen35-0p8b-prior-answer-format-q6-memory-stop.json) ·
[Ledger receipt](2026-12-17-qwen35-0p8b-prior-answer-format-initial-adoption.json) ·
[Earlier natural-history finding](2026-12-17-qwen35-0p8b-competing-tools.md)

Rebuild the initial table from the public evidence with
`python -m scripts.compare_protected_path_history`. The reader checks
the prior control and interruption digests, the matched rendered inputs,
the current file evidence and the ungraded stop. The full comparison
requires a separate report containing all 48 cases.
