# Inkling Compact32 in Continue on Windows

**Two checkpoints cut time on three matched follow-ups by 80%.
Raising the context to 4K kept the original question through the last
file read. None of the three live sessions finished its answer in
20 minutes.** The first run's four complete turns spent 1,069.25
of 1,179.28 seconds processing inputs (90.7%). Continue preserved the full
prior message list on every follow-up and requested prompt caching. The
server logged a forced full prefill on each follow-up.

## The question

The [unchanged Lantern worktree](../benchmarks/plans/failed-read-v1.json)
already implements the right retry delay. The assistant must check both
linked instructions, the policy and the source before recommending no
change and citing the policy. The user supplied only the root document
and question to the dedicated VS Code Continue Agent. Its two available
tools were `read_file` and `edit_existing_file`.

## Baseline with context checkpoints disabled

| Turn | Verified action | Input | Reported cached | Prompt processing | Decoding | Turn |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Requested the attached `AGENTS.md` again | 1,127 | 0 | 235.56 s | 28.60 s | 264.22 s |
| 2 | Requested `.github/copilot-instructions.md` | 1,277 | 0 | 253.99 s | 27.69 s | 281.73 s |
| 3 | Requested `.claude/CLAUDE.md` | 1,380 | 0 | 277.79 s | 27.36 s | 305.22 s |
| 4 | Requested `docs/rules/current.md` | 1,513 | 0 | 301.91 s | 25.50 s | 327.48 s |
| 5 | Exact policy returned in the unfinished request | 1,599 | No reuse in log | Interrupted | — | Outside the completed prefix |

The first four replies were tool calls. The fifth request contained
the current policy bytes under the correct call ID, but it had no
reply at the 1,200-second cutoff. The transport closed during cleanup.
Only the three returns within completed turns enter the scored route.
No Python source read, accepted edit, final answer or isolated grade
was recorded. The original workspace remained unchanged.

The [four supplied sources](2026-12-17-inkling32-four-attachment-cap32.md)
had yielded correct raw Python in 311.70 s. That test gave the model
the sources at once. The editor workload spends most of its time on
earlier turns repeated in the prompt.

## Configuration and memory

The [Compact32 artifact](https://huggingface.co/drofn/Inkling-2-Mini-8GB-GGUF/tree/1101a9e52698296910262e191abde703e4f9e2ea)
ran on the pinned CPU-only b13016 variant. One 3,072-token slot,
four threads, 32/32 batches, CPU F16 K/V, no GPU layers or speculative
decoding, minimal reasoning, a 32-token reasoning budget and a
1,024-token reply allowance. Temperature 0, seed 73, top-p 0.95,
top-k 20. Keep the model pack's 32K label distinct from the slot size.

Before the editor opened, available RAM was 8.46 GiB and Windows
commit headroom 18.36 GiB. Native admission observed 7.46 and
16.87 GiB. The run reached 1.50 GiB resident memory and 0.99 GiB
sampled private memory. The two CPU K/V buffers were 96 and 200
MiB. The configured process-tree commit cap was 4 GiB. The Job
exited, its process tree was empty, the editor debugger closed and
all 79 monitored event records were unchanged.

## Why test checkpoints

The engine reported that its slot could not reuse the earlier state.
The server's [restore path](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/tools/server/server-context.cpp#L4241-L4269)
allows a checkpoint to restore state before it falls back to full
processing. This matters for a hybrid model with recurrent and sliding
window state. The client setting `cache_prompt=true` alone gave no
speedup here. A larger context would not address this particular
limit. All five requests were under the 3,072-token slot even with
the reply allowance included.

The matched trial changes only `--ctx-checkpoints 0` to
`--ctx-checkpoints 2`. Keep `--cache-ram 0`, the GPU settings and the
model weights constant. Compare the actual returned file, retained
tokens, repeat latency and total cost of a correct answer.

## Two checkpoints reduced work on the same file calls

The first request matched byte for byte. Requests two through five
matched after normalizing generated tool-call IDs. The client sent
the same token counts, with the same files returned. Both profiles
completed the first four calls and chose the same paths. The fifth
baseline reply never finished, so it contributes no timing ratio.

| Turn | Input | Restored | Reprocessed | Prompt s, off → on | Turn s, off → on |
|---:|---:|---:|---:|---:|---:|
| 1 | 1,127 | 0 | 1,127 | 235.56 → 230.77 | 264.22 → 261.14 |
| 2 | 1,277 | 1,123 | 154 | 253.99 → 34.93 | 281.73 → 63.62 |
| 3 | 1,380 | 1,273 | 107 | 277.79 → 25.98 | 305.22 → 56.30 |
| 4 | 1,513 | 1,376 | 137 | 301.91 → 33.21 | 327.48 → 59.16 |

The 3 matched follow-ups took **914.44 s → 179.08 s** (5.11× faster). Including the cold opening, the same 4 calls took **1178.65 s → 440.22 s** (2.68× faster).

Each of the three follow-ups restored a 163.67 MiB state. Sampled
private memory peaked at 1.31 GiB, up about 0.32 GiB. The two KV
buffers still totaled 296 MiB. The setting helped by preserving
state across requests. It did not increase the slot or accelerate
the initial read. These are single paired runs on one PC.

### What still failed

The fifth call restored 1,509 of 1,599 tokens and requested
`src/retry.py` in 59.38 s. The following request included the exact
contents of all five files. Its user message had disappeared. The
server invalidated both checkpoints and restarted prompt processing
from zero on 1,577 tokens.

The native log shows **15 reasoning budget reactivations** on that
turn, each time with 32 tokens available. This budget applied to
individual reasoning blocks in the observed request. A separate
whole-answer limit and wall clock still matter. No qualifying final
reply appeared by 1,200 seconds. The original question was missing,
so even a later answer would have been a separate diagnostic.

The first five replies established the full linked instruction route.
The returned Python file is outside that scored prefix. The editor
made no change.

[Two-checkpoint evidence](2026-12-17-inkling32-lantern-checkpoint2-live-continue.json) ·
[Second ledger entry](2026-12-17-inkling32-lantern-checkpoint2-live-continue-adoption.json) ·
[Recompute matched timings](../scripts/compare_inkling_checkpoints.py)

## Keeping the question through the last file read

We increased only the Continue context and the native slot from 3,072
to 4,096. We kept the earlier backend alias so that the first request
would be identical. The native properties and client configuration
establish the actual sizes. Turns two through five matched after
normalizing tool-call IDs. Both sessions got the same five exact files.

| Slot | CPU KV | Original question on turn 6 | Restored / input | Budget restarts | Final by 1,200 s |
|---:|---:|---|---:|---:|---|
| 3,072 | 296 MiB | No | 0 / 1,577 | 15 | No |
| 4,096 | 328 MiB | Yes | 1,595 / 1,781 | 26 | No |

The larger slot cost another 32 MiB of CPU KV. Continue kept the
user's instructions and the server processed just 186 new prompt
tokens. The five completed calls took 483.84 s in total. By the
deadline the last native progress line showed 917 generated tokens
on the sixth request. The runtime exhausted and restarted the
32-token reasoning budget 26 times. This is a lower bound on tokens
generated, because the stream was interrupted. The two final prompts
and generation windows differ, so the restart counts describe each
run separately.

All five exact file returns reached request six. Four are within
completed replies. The session leaves the original code intact and
earns no final-answer credit. A larger slot fixed one specific loss
of history. The new evidence also rules out that missing question
as the only explanation for repeated reasoning on this task.

The CPU process reached 1.50 GiB resident and 1.35 GiB private.
Available RAM fell from 8.47 GiB before opening the editor to a low
of 5.30 GiB. Minimum commit headroom was 14.88 GiB. No GPU layers
were requested. All 79 monitored event records matched and the
owned Job and test window closed cleanly.

[4K wire and resource evidence](2026-12-17-inkling32-lantern-checkpoint2-4k-live-continue.json) ·
[4K ledger entry](2026-12-17-inkling32-lantern-checkpoint2-4k-live-continue-adoption.json)

The next diagnostic uses the last serialized request with the same
tools listed, no actions executed and a native budget of 128. Cold
processing of a single request has a different time cost from the
six-turn test in Continue.

The [first 128-token replay](2026-12-17-inkling32-lantern-final-request-cap128.md)
stopped on available host memory during prefill. It provides no
evidence yet on whether the larger budget prevents the loop.

```powershell
python -m scripts.compare_inkling_checkpoints --check reports/2026-12-17-inkling32-lantern-live-cache.md
```

[Live request and resource evidence](2026-12-17-inkling32-lantern-unchanged-live-continue.json) ·
[Ledger adoption](2026-12-17-inkling32-lantern-unchanged-live-continue-adoption.json) ·
[Earlier compact editor comparisons](2026-12-17-lantern-live-comparison.md)
