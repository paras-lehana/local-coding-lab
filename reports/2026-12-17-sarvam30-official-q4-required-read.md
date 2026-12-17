# Sarvam 30B Q4 recovered all four file answers with an explicit zero budget

**Four correct answers in the extended window, zero within 90 s.**
The single required tool was `read_file`. A second request removed
tools and constrained the final answer to JSON. We changed only
`reasoning_budget_tokens` from unspecified to zero on both requests.
The model weights, template, server command, prompt, temperature,
output limit and deadlines stayed fixed. The original Hindi and English
openings had byte-identical rendered prompts across the two conditions.

| Case with budget 0 | Read call | Final reply | Whole case | Verified result |
|---|---:|---:|---:|---|
| Original Hindi path | 52.77 s | 62.86 s | 115.86 s | Exact path and marker |
| English alternative | 46.31 s | 57.56 s | 104.14 s | Exact path and its different marker |
| Changed Hindi file | 67.36 s | 152.97 s | 220.63 s | Read again and returned new marker |
| Missing Hindi file | 128.88 s | 87.19 s | 216.42 s | Read again and returned null |

The sampler logged immediate enforcement on eight of eight requests.
Every opening produced one valid 22-token call. Three calls returned
actual contents. The fourth returned the missing-file signal. All four
final answers were strict JSON. The changed and missing cases started
from the same four original messages and had identical requests before
the fresh read. The result changed with the filesystem. The two
follow-ups in the uncapped arm had no usable history, so these later
inputs cannot form matched pairs across the two settings.

During the zero-budget run the minimum available RAM was 3.01 GiB,
close to the 3 GiB stop threshold. Available commit stayed above
12.59 GiB. The recorded Job closed cleanly with unchanged monitored
events, and no request reused cached prompt tokens.

**Use this as a narrow tool-routing control.** It demonstrates a way
to finish constrained reads. It does not demonstrate voluntary tool
choice, general Hindi proficiency, better code or a working editor
save. Keep reasoning on for the implementation comparison and test
zero on retrieval alone before recommending a split policy.

[Budget-zero evidence](2026-12-17-sarvam30-official-q4-tool-budget0-native.json) ·
[Ledger proof](2026-12-17-sarvam30-official-q4-tool-budget0-adoption.json) ·
[Original proof](2026-12-17-sarvam30-official-q4-tool-template-off-adoption.json)

## Original run without a numeric budget

**The thinking-off marker alone failed to leave enough output for a
valid tool call.** On the publisher's Q4_K_M version, each opening
request ended at the 128-token limit. The server returned one incomplete
call record per request, no parseable read arguments and no visible
answer. The client opened zero files. No secondary answer request ran.

## Four cases, two distinct opening requests

| Case | Input time | Decode tokens/s | Whole case | Observation |
|---|---:|---:|---:|---|
| Hindi original | 30.51 s | 0.80 | 189.27 s | No valid read |
| English alternative | 26.73 s | 0.86 | 175.34 s | No valid read |
| Changed Hindi file | 25.05 s | 0.87 | 171.27 s | Cold repeat |
| Missing Hindi file | 25.25 s | 0.86 | 172.75 s | Cold repeat |

The Hindi, changed and missing openings had identical request hashes.
There was no successful original exchange to carry forward. Without
a valid call the model could never observe the changed directory.
This measures a repeated delivery failure. The ability to use updated
information or report a missing file remains ungraded.

Every rendered prompt contained the native `<|nothink|>` marker, the
tool declaration and the exact requested path. The API still returned
a nonempty reasoning field on all four. All requests exceeded the
90-second comparison window. They each ended inside the separate
600-second diagnostic window because the server ran out of output
tokens. Allowing a longer wait alone would leave that limit unchanged.
No reasoning text or raw client transcript is published.

## Test conditions and decision

- Windows, CPU-only b13016, six official shards, 4,096 context, one
  slot, four threads, batch and microbatch 32, 1.25 GiB resident cap.
  The server reserved 76 MiB of F16 attention KV on CPU.
- Each opening contained 149 input tokens. Temperature zero, seed 73,
  no prompt cache reuse, no numeric reasoning cap, 128 output tokens
  per request. A single required read would have been followed by a
  separate JSON schema with no tools. Requests were non-streaming.
- Minimum available physical memory was 6.53 GiB and minimum available
  commit was 11.75 GiB. No change to the monitored event history.
  The native process exited and its Job was empty.

Both the Hindi and English controls failed before providing any file
contents. Do not use this result to rank language fluency. The prior
literal-copy test separately demonstrated translation of a protected
filename. The numeric control above followed a separate live
[Qwen4 editor check](2026-12-17-qwen4-continue-residency.md).
An initial retry stopped during predecessor verification without
launching a model. The new run bound the earlier and current evidence
directories separately and verified both before launch.

[Per-request hashes, timings and resource evidence](2026-12-17-sarvam30-official-q4-tool-template-off-native.json) ·
[Earlier literal and coding retry](2026-12-17-sarvam30-official-q4-code-ws125.md) ·
[Compact Qwen experiment](2026-12-17-qwen35-0p8b-tool-freshness.md) ·
[Editor and budget registration](2026-12-17-qwen4-editor-reserve-and-sarvam-order.json) ·
[Official model and shard instructions](https://huggingface.co/sarvamai/sarvam-30b-gguf#inference)
